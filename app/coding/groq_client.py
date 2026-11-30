import json
import os
import subprocess
from pathlib import Path

from dotenv import load_dotenv
from groq import AsyncGroq

load_dotenv()

class GroqCodingClient:

    def __init__(self):
        self.model = "openai/gpt-oss-120b"

    def _get_client(self):
        api_key = os.getenv("GROQ_CODING_API")

        if not api_key:
            raise RuntimeError(
                "GROQ_CODING_API is not configured."
            )

        return AsyncGroq(api_key=api_key)

    async def develop(
        self,
        workspace: Path,
        prompt: str,
    ) -> str:

        client = self._get_client()

        messages = [
            {
                "role": "system",
                "content": (
                    "You are an autonomous software development agent.\n\n"
                    "You have full development access to the current "
                    "workspace.\n\n"
                    "You can inspect files, create files, modify files, "
                    "delete files, execute terminal commands, install "
                    "dependencies, run tests, inspect errors and fix "
                    "problems.\n\n"
                    "Work only inside the current workspace.\n"
                    "Actually build the project. Do not merely explain "
                    "what should be done.\n\n"
                    "Continue working until the implementation is "
                    "complete and tested."
                ),
            },
            {
                "role": "user",
                "content": prompt,
            },
        ]

        tools = self._get_tools()

        while True:

            response = await client.chat.completions.create(
                model=self.model,
                messages=messages,
                tools=tools,
                tool_choice="auto",
            )

            message = response.choices[0].message

            messages.append(
                {
                    "role": "assistant",
                    "content": message.content,
                    "tool_calls": [
                        {
                            "id": call.id,
                            "type": "function",
                            "function": {
                                "name": call.function.name,
                                "arguments": call.function.arguments,
                            },
                        }
                        for call in (message.tool_calls or [])
                    ],
                }
            )

            if not message.tool_calls:
                return message.content or "Development completed."

            for tool_call in message.tool_calls:

                result = await self._execute_tool(
                    workspace=workspace,
                    name=tool_call.function.name,
                    arguments=tool_call.function.arguments,
                )

                messages.append(
                    {
                        "role": "tool",
                        "tool_call_id": tool_call.id,
                        "content": result,
                    }
                )

    def _get_tools(self):

        return [
            {
                "type": "function",
                "function": {
                    "name": "list_files",
                    "description": (
                        "List files and directories inside the workspace."
                    ),
                    "parameters": {
                        "type": "object",
                        "properties": {},
                    },
                },
            },
            {
                "type": "function",
                "function": {
                    "name": "read_file",
                    "description": (
                        "Read a text file from the workspace."
                    ),
                    "parameters": {
                        "type": "object",
                        "properties": {
                            "path": {
                                "type": "string",
                                "description": (
                                    "Path relative to the workspace."
                                ),
                            }
                        },
                        "required": ["path"],
                    },
                },
            },
            {
                "type": "function",
                "function": {
                    "name": "write_file",
                    "description": (
                        "Create or completely replace a text file "
                        "inside the workspace."
                    ),
                    "parameters": {
                        "type": "object",
                        "properties": {
                            "path": {
                                "type": "string",
                                "description": (
                                    "Path relative to the workspace."
                                ),
                            },
                            "content": {
                                "type": "string",
                                "description": (
                                    "Complete file contents."
                                ),
                            },
                        },
                        "required": ["path", "content"],
                    },
                },
            },
            {
                "type": "function",
                "function": {
                    "name": "run_command",
                    "description": (
                        "Run a terminal command inside the workspace. "
                        "Use this for installing dependencies, running "
                        "tests, building the project, and inspecting "
                        "command output."
                    ),
                    "parameters": {
                        "type": "object",
                        "properties": {
                            "command": {
                                "type": "string",
                                "description": (
                                    "Terminal command to run."
                                ),
                            }
                        },
                        "required": ["command"],
                    },
                },
            },
        ]

    async def _execute_tool(
        self,
        workspace: Path,
        name: str,
        arguments: str,
    ) -> str:

        try:

            args = json.loads(arguments)

            if name == "list_files":

                result = subprocess.run(
                    [
                        "find",
                        ".",
                        "-maxdepth",
                        "3",
                        "-type",
                        "f",
                    ],
                    cwd=workspace,
                    capture_output=True,
                    text=True,
                    timeout=30,
                )

                return result.stdout or "No files found."

            if name == "read_file":

                path = self._safe_path(
                    workspace,
                    args["path"],
                )

                return path.read_text(
                    encoding="utf-8"
                )

            if name == "write_file":

                path = self._safe_path(
                    workspace,
                    args["path"],
                )

                path.parent.mkdir(
                    parents=True,
                    exist_ok=True,
                )

                path.write_text(
                    args["content"],
                    encoding="utf-8",
                )

                return (
                    f"File written successfully: "
                    f"{args['path']}"
                )

            if name == "run_command":

                result = subprocess.run(
                    args["command"],
                    cwd=workspace,
                    shell=True,
                    capture_output=True,
                    text=True,
                    timeout=300,
                )

                return (
                    f"Exit code: {result.returncode}\n\n"
                    f"STDOUT:\n{result.stdout}\n\n"
                    f"STDERR:\n{result.stderr}"
                )

            return f"Unknown tool: {name}"

        except subprocess.TimeoutExpired:

            return "Command timed out after 300 seconds."

        except Exception as exc:

            return (
                f"Tool execution failed: "
                f"{type(exc).__name__}: {exc}"
            )

    def _safe_path(
        self,
        workspace: Path,
        relative_path: str,
    ) -> Path:

        workspace = workspace.resolve()

        path = (
            workspace / relative_path
        ).resolve()

        if (
            path != workspace
            and workspace not in path.parents
        ):
            raise ValueError(
                "Access outside the project workspace "
                "is not allowed."
            )

        return path