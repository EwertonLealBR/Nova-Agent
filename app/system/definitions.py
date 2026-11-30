EXECUTE_COMMAND_DEFINITION = {
    "type": "function",
    "function": {
        "name": "system_execute_command",
        "description": (
            "PRIMARY SYSTEM AND TERMINAL INTERFACE for Nova. "
            "Use this tool whenever the user asks Nova to interact with the computer, "
            "inspect or navigate directories, discover projects, run applications, "
            "start or stop processes, install packages, execute scripts, run tests, "
            "use git, inspect system state, build software, modify projects through "
            "shell commands, or perform any general operating-system task. "
            "This executes real shell commands inside the Nova virtual machine with "
            "the permissions of the Nova process. "
            "Prefer this tool over system_list_directory for general exploration or "
            "project discovery. Use the dedicated filesystem tools only when a precise "
            "file read/write/create/delete/search operation is more appropriate."
        ),
        "parameters": {
            "type": "object",
            "properties": {
                "command": {
                    "type": "string",
                    "description": (
                        "The actual shell command to execute. "
                        "Use normal Linux shell commands such as pwd, ls, cd, find, "
                        "grep, cat, mkdir, cp, mv, rm, python, pip, git, npm, "
                        "and commands needed to run or inspect applications."
                    ),
                },
                "cwd": {
                    "type": "string",
                    "description": (
                        "Working directory for the command. "
                        "Use an absolute path when operating outside the Nova project "
                        "workspace. Defaults to the current Nova workspace."
                    ),
                },
                "timeout": {
                    "type": "integer",
                    "description": "Maximum execution time in seconds. Defaults to 120.",
                },
            },
            "required": ["command"],
        },
    },
}


LIST_DIRECTORY_DEFINITION = {
    "type": "function",
    "function": {
        "name": "system_list_directory",
        "description": (
            "List the contents of a specific directory when a precise directory listing "
            "is required. This is a specialized filesystem operation. "
            "For general computer interaction, project discovery, navigation, or running "
            "commands, prefer system_execute_command instead."
        ),
        "parameters": {
            "type": "object",
            "properties": {
                "path": {
                    "type": "string",
                    "description": "Directory path to inspect.",
                }
            },
            "required": [],
        },
    },
}


READ_FILE_DEFINITION = {
    "type": "function",
    "function": {
        "name": "system_read_file",
        "description": (
            "Read the contents of a specific file when the file is already known. "
            "Use this for precise file reading. For general project exploration or "
            "finding files, prefer system_execute_command."
        ),
        "parameters": {
            "type": "object",
            "properties": {
                "path": {
                    "type": "string",
                    "description": "Path of the file to read.",
                }
            },
            "required": ["path"],
        },
    },
}


WRITE_FILE_DEFINITION = {
    "type": "function",
    "function": {
        "name": "system_write_file",
        "description": (
            "Create or overwrite a specific file with complete supplied content. "
            "Use this when Nova already knows the exact file and content to write. "
            "For broader development operations, prefer system_execute_command."
        ),
        "parameters": {
            "type": "object",
            "properties": {
                "path": {
                    "type": "string",
                    "description": "Path of the file to create or overwrite.",
                },
                "content": {
                    "type": "string",
                    "description": "Complete content to write into the file.",
                },
            },
            "required": ["path", "content"],
        },
    },
}


CREATE_DIRECTORY_DEFINITION = {
    "type": "function",
    "function": {
        "name": "system_create_directory",
        "description": (
            "Create a specific directory when Nova needs a direct filesystem operation. "
            "For general directory navigation or system interaction, prefer "
            "system_execute_command."
        ),
        "parameters": {
            "type": "object",
            "properties": {
                "path": {
                    "type": "string",
                    "description": "Directory path to create.",
                }
            },
            "required": ["path"],
        },
    },
}


DELETE_FILE_DEFINITION = {
    "type": "function",
    "function": {
        "name": "system_delete_file",
        "description": (
            "Delete a specific file when Nova has identified the exact file that should "
            "be removed. For broader cleanup or system operations, prefer "
            "system_execute_command."
        ),
        "parameters": {
            "type": "object",
            "properties": {
                "path": {
                    "type": "string",
                    "description": "Path of the file to delete.",
                }
            },
            "required": ["path"],
        },
    },
}


SEARCH_FILES_DEFINITION = {
    "type": "function",
    "function": {
        "name": "system_search_files",
        "description": (
            "Search the contents of files for a specific text query when a targeted "
            "content search is required. For general project discovery, directory "
            "navigation, or system exploration, prefer system_execute_command and "
            "standard shell tools such as find, grep, and rg."
        ),
        "parameters": {
            "type": "object",
            "properties": {
                "path": {
                    "type": "string",
                    "description": "Root directory from which to search.",
                },
                "query": {
                    "type": "string",
                    "description": "Text to search for inside files.",
                },
            },
            "required": ["path", "query"],
        },
    },
}