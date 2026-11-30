from app.github.repository import GitHubRepositoryService


_service = GitHubRepositoryService()


def github_create_repository(
    name: str,
    private: bool = True,
    description: str = "",
):
    """Create a GitHub repository."""

    return _service.create_repository(
        name=name,
        private=private,
        description=description,
    )


def github_list_repositories(limit: int = 10):
    """List Nova's GitHub repositories."""

    return _service.list_repositories(
        limit=limit,
    )


def github_get_repository(repository: str):
    """Get information about a GitHub repository."""

    return _service.get_repository(
        repository=repository,
    )
