from app.github.client import GitHubClient
import os
import subprocess


class GitHubRepositoryService:

    def __init__(self):
        self.client = GitHubClient()
        self.project_dir = os.getcwd()

    def create_repository(
        self,
        name: str,
        private: bool = True,
        description: str = "",
    ):
        args = [
            "repo",
            "create",
            name,
        ]

        args.append("--private" if private else "--public")

        if description:
            args.extend([
                "--description",
                description,
            ])

        return self.client.run(*args)

    def list_repositories(self, limit: int = 10):
        return self.client.run(
            "repo",
            "list",
            "Nova-agent115",
            "--limit",
            str(limit),
        )

    def get_repository(self, repository: str):
        return self.client.run(
            "repo",
            "view",
            repository,
        )

    def publish_project(
        self,
        repo_name: str,
        commit_message: str = "Update project",
        private: bool = True,
        description: str = "",
    ):
        """
        Publish the current project to GitHub.

        If the repository does not exist, create it.
        Then add, commit and push the current project.
        """

        # Check existing GitHub repositories
        repos = self.list_repositories(limit=100)

        repo_exists = any(
            line.strip().split()[0] == repo_name
            for line in repos.splitlines()
            if line.strip()
        )

        # Create repository if needed
        if not repo_exists:
            self.create_repository(
                name=repo_name,
                private=private,
                description=description,
            )

        # Check local git repository
        status = subprocess.run(
            ["git", "status", "--short"],
            cwd=self.project_dir,
            capture_output=True,
            text=True,
        )

        if status.returncode != 0:
            raise RuntimeError(
                "Current directory is not a Git repository."
            )

        # Stage changes
        subprocess.run(
            ["git", "add", "-A"],
            cwd=self.project_dir,
            check=True,
        )

        # Commit
        commit = subprocess.run(
            ["git", "commit", "-m", commit_message],
            cwd=self.project_dir,
            capture_output=True,
            text=True,
        )

        # No changes to commit is okay
        if commit.returncode != 0 and "nothing to commit" not in (
            commit.stdout + commit.stderr
        ):
            raise RuntimeError(commit.stderr.strip())

        # Configure remote if missing
        remote = subprocess.run(
            ["git", "remote", "get-url", "origin"],
            cwd=self.project_dir,
            capture_output=True,
            text=True,
        )

        if remote.returncode != 0:
            subprocess.run(
                [
                    "git",
                    "remote",
                    "add",
                    "origin",
                    f"git@github.com:Nova-agent115/{repo_name}.git",
                ],
                cwd=self.project_dir,
                check=True,
            )

        # Push
        push = subprocess.run(
            ["git", "push", "-u", "origin", "HEAD"],
            cwd=self.project_dir,
            capture_output=True,
            text=True,
        )

        if push.returncode != 0:
            raise RuntimeError(push.stderr.strip())

        return {
            "status": "success",
            "repository": f"Nova-agent115/{repo_name}",
            "message": commit_message,
            "git_status": status.stdout.strip(),
            "push": push.stdout.strip(),
        }