
CREATE_REPOSITORY_DEFINITION = {
    "type": "function",
    "function": {
        "name": "github_create_repository",
        "description": (
            "Create a new GitHub repository under the Nova GitHub account. "
            "Use this when the user explicitly asks Nova to create a "
            "GitHub repository."
        ),
        "parameters": {
            "type": "object",
            "properties": {
                "name": {
                    "type": "string",
                    "description": (
                        "The name of the GitHub repository to create."
                    ),
                },
                "private": {
                    "type": "boolean",
                    "description": (
                        "Whether the repository should be private. "
                        "Defaults to true."
                    ),
                    "default": True,
                },
                "description": {
                    "type": "string",
                    "description": (
                        "Optional description for the repository."
                    ),
                    "default": "",
                },
            },
            "required": [
                "name",
            ],
        },
    },
}


LIST_REPOSITORIES_DEFINITION = {
    "type": "function",
    "function": {
        "name": "github_list_repositories",
        "description": (
            "List repositories belonging to the Nova GitHub account."
        ),
        "parameters": {
            "type": "object",
            "properties": {
                "limit": {
                    "type": "integer",
                    "description": (
                        "Maximum number of repositories to return."
                    ),
                    "default": 10,
                }
            },
            "required": [],
        },
    },
}


GET_REPOSITORY_DEFINITION = {
    "type": "function",
    "function": {
        "name": "github_get_repository",
        "description": (
            "Get information about a specific GitHub repository."
        ),
        "parameters": {
            "type": "object",
            "properties": {
                "repository": {
                    "type": "string",
                    "description": (
                        "Repository name such as "
                        "'Nova-agent115/Nova-Test-Repo' "
                        "or 'Nova-Test-Repo'."
                    ),
                }
            },
            "required": [
                "repository",
            ],
        },
    },
}
PUBLISH_PROJECT_DEFINITION = {
    "type": "function",
    "function": {
        "name": "github_publish_project",
        "description": (
            "Publish the current project to GitHub. "
            "First check whether a repository with the given name "
            "exists under the Nova GitHub account. If it does not "
            "exist, create it. Then stage changes, commit them, "
            "configure the remote if necessary, and push the project."
        ),
        "parameters": {
            "type": "object",
            "properties": {
                "repo_name": {
                    "type": "string",
                    "description": (
                        "GitHub repository name for the current project."
                    ),
                },
                "commit_message": {
                    "type": "string",
                    "description": "Git commit message.",
                    "default": "Update project",
                },
                "private": {
                    "type": "boolean",
                    "description": "Whether the repository should be private.",
                    "default": True,
                },
                "description": {
                    "type": "string",
                    "description": "Optional repository description.",
                    "default": "",
                },
            },
            "required": ["repo_name"],
        },
    },
}