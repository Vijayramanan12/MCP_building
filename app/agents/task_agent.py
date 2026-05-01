import json
from app.services.tool_executor import call_tool
from app.llm.client import Client
import dotenv, os

dotenv.load_dotenv()

ALLOWED_TOOLS = ["list_files", "read_file", "web_search"]
PATH = os.getenv("ACCESS_PATH")
SEND_KEYWORD = ["send", "get me", "give me"]

class TaskAgent:
    def __init__(self):
        self.llm = Client()

    def _build_prompt(self, text: str) -> str:
        list_example = json.dumps({
            "tool": "list_files",
            "input": {"path": PATH}
        }, indent=2)

        read_example = json.dumps({
            "tool": "read_file",
            "input": {"path": f"{PATH}/filename.docx"}
        }, indent=2)

        search_example = json.dumps({
            "tool": "web_search",
            "input": {"query": "your search query here"}
        }, indent=2)

        return (
            "You are a task-solving agent.\n\n"
            "Available tools:\n"
            f"  - list_files  : use when user wants to see what files exist in {PATH}\n"
            f"  - read_file   : use when user wants to read OR get a specific file from {PATH}\n"
            "  - web_search  : use when user wants to search the internet for any information\n\n"
            "Rules:\n"
            "  - For list_files, path is always the directory\n"
            f"  - For read_file, path must be the FULL path: {PATH}/filename\n"
            "  - For web_search, provide a clear and concise search query\n\n"
            "Examples:\n"
            f"list_files  → {list_example}\n"
            f"read_file   → {read_example}\n"
            f"web_search  → {search_example}\n\n"
            "Respond ONLY with JSON if a tool is needed, otherwise answer normally.\n\n"
            f"Task: {text}"
        )

    def _want_files(self, text: str) -> bool:
        return any(keyword in text.lower() for keyword in SEND_KEYWORD)

    async def run(self, text: str) -> str:
        prompt = self._build_prompt(text)
        response = self.llm.generate(prompt)

        try:
            data = json.loads(response)
            tool = data.get("tool")
            input_data = data.get("input")

            if tool not in ALLOWED_TOOLS:
                return f"Invalid tool request: '{tool}'"

            if not isinstance(input_data, dict):
                input_data = {}

            # Only file tools need a path fallback
            if tool in ["list_files", "read_file"] and "path" not in input_data:
                input_data["path"] = PATH

            result = await call_tool(tool, input_data)

            # Send file directly if user asked to get/send it
            if tool == "read_file" and self._want_files(text):
                return {"type": "file", "path": input_data["path"]}

            summary_prompt = (
                f"The user asked: {text}\n"
                f"The tool '{tool}' returned: {result}\n"
                "Summarize this result in a user-friendly way."
            )
            return self.llm.generate(summary_prompt)

        except json.JSONDecodeError:
            return response

        except Exception as e:
            return f"Agent error: {str(e)}"
