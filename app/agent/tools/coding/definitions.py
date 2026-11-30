DEVELOP_PROJECT_DEFINITION = {
    "type": "function",
    "function": {
        "name": "develop_project",
        "description": (
            "Build a complete software project using the autonomous "
            "Antigravity coding agent. Use this when the user explicitly "
            "asks Nova to create, build, or develop an entire project."
        ),
        "parameters": {
            "type": "object",
            "properties": {
                "project_name": {
                    "type": "string",
                    "description": (
                        "A short name for the project, such as "
                        "'expense-tracker' or 'weather-api'."
                    ),
                },
                "requirements": {
                    "type": "string",
                    "description": (
                        "The complete description of what the project "
                        "should do and any requirements specified by "
                        "the user."
                    ),
                },
            },
            "required": [
                "project_name",
                "requirements",
            ],
        },
    },
}
