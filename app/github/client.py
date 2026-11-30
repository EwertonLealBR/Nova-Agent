import os
import subprocess


class GitHubClient:

    def __init__(self):
        self.env = os.environ.copy()
        self.env["GH_CONFIG_DIR"] = os.path.expanduser(
            "~/.config/nova-gh"
        )

    def run(self, *args: str):
        command = ["gh", *args]

        result = subprocess.run(
            command,
            env=self.env,
            capture_output=True,
            text=True,
        )

        if result.returncode != 0:
            raise RuntimeError(
                result.stderr.strip()
                or result.stdout.strip()
                or "GitHub command failed."
            )

        return result.stdout.strip()