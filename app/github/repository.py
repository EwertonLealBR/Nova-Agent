from app.github.client import GitHubClient


class GitHubRepositoryService:

    def __init__(self):
        self.client = GitHubClient()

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

        if private:
            args.append("--private")
        else:
            args.append("--public")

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