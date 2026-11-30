from app.system.filesystem import (
    list_directory,
    read_file,
    write_file,
    create_directory,
    delete_file,
    search_files,
)

from app.system.terminal import execute_command


async def system_list_directory(path: str = "."):
    return list_directory(path)


async def system_read_file(path: str):
    return read_file(path)


async def system_write_file(path: str, content: str):
    return write_file(path, content)


async def system_create_directory(path: str):
    return create_directory(path)


async def system_delete_file(path: str):
    return delete_file(path)


async def system_search_files(path: str, query: str):
    return search_files(path, query)


async def system_execute_command(
    command: str,
    cwd: str = ".",
    timeout: int = 120,
):
    return execute_command(command, cwd, timeout)