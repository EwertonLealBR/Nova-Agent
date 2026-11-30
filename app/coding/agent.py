from pathlib import Path
import re

from app.coding.client import AntigravityClient
from app.coding.groq_client import GroqCodingClient


class ProjectDevelopmentAgent:

    def __init__(self):
        self.client = AntigravityClient()
        self.groq_client = GroqCodingClient()

        self.workspace_root = Path(
            "~/nova-workspace"
        ).expanduser().resolve()

        self.workspace_root.mkdir(
            parents=True,
            exist_ok=True,
        )

    def _sanitize_name(self, name: str) -> str:
        name = name.strip().lower()
        name = re.sub(r"[^a-z0-9_-]+", "-", name)
        name = re.sub(r"-+", "-", name)
        name = name.strip("-_")

        if not name:
            raise ValueError("Invalid project name.")

        return name

    async def develop(
        self,
        project_name: str,
        requirements: str,
    ) -> str:

        safe_name = self._sanitize_name(project_name)

        workspace = (
            self.workspace_root / safe_name
        )

        if workspace.exists():
            raise FileExistsError(
                f"Project workspace already exists: {workspace}"
            )

        workspace.mkdir(
            parents=True
        )

        prompt = f"""
You are the autonomous software development agent.

Build the project described below in the current workspace.

Project name:
{project_name}

Requirements:
{requirements}

You have full development access to this workspace.

You are responsible for deciding:
- the appropriate technology stack
- project architecture
- directory structure
- files required
- dependencies
- implementation details
- testing strategy

Actually create and implement the project. Do not merely explain what should be done.

After implementation:
1. Install required dependencies if necessary.
2. Run the project's tests.
3. Fix any failures you encounter.
4. Run the relevant tests again.
5. Verify the final implementation.
6. Provide a concise summary of what you created and the test results.

Do not modify files outside the current project workspace.
"""

        # -------------------------------------------------
        # PRIMARY: ANTIGRAVITY
        # -------------------------------------------------

        try:

            print(
                "[Coding Agent] Using Antigravity..."
            )

            result = self.client.develop(
                workspace=workspace,
                prompt=prompt,
            )

            print(
                "[Coding Agent] Antigravity completed."
            )

            return result

        except Exception as exc:

            print(
                f"[Coding Agent] Antigravity failed: "
                f"{type(exc).__name__}: {exc}"
            )

            print(
                "[Coding Agent] Falling back to Groq..."
            )

        # -------------------------------------------------
        # FALLBACK: GROQ
        # -------------------------------------------------

        try:

            result = await self.groq_client.develop(
                workspace=workspace,
                prompt=prompt,
            )

            print(
                "[Coding Agent] Groq completed."
            )

            return result

        except Exception as exc:

            print(
                f"[Coding Agent] Groq failed: "
                f"{type(exc).__name__}: {exc}"
            )

            raise RuntimeError(
                "All coding agents failed."
            ) from exc