import os
import subprocess
from pathlib import Path


class AntigravityClient:

    def __init__(self):
        self.env = os.environ.copy()

    def develop(
        self,
        workspace: Path,
        prompt: str,
    ) -> str:

        command = [
            "agy",
            "--mode",
            "accept-edits",
            "--dangerously-skip-permissions",
            "--print",
            prompt,
        ]

        result = subprocess.run(
            command,
            cwd=workspace,
            env=self.env,
            capture_output=True,
            text=True,
        )

        if result.returncode != 0:
            raise RuntimeError(
                result.stderr.strip()
                or result.stdout.strip()
                or "Antigravity development failed."
            )

        return result.stdout.strip()
