from pathlib import Path


WORKSPACE_ROOT = Path.cwd().resolve()

def _resolve_path(path: str) -> Path:
    return Path(path).expanduser().resolve()


def list_directory(path: str = ".") -> list[str]:
    directory = _resolve_path(path)

    if not directory.exists():
        raise FileNotFoundError(f"Directory does not exist: {path}")

    if not directory.is_dir():
        raise NotADirectoryError(f"Not a directory: {path}")

    return sorted(
        [
            f"{item.name}/" if item.is_dir() else item.name
            for item in directory.iterdir()
        ]
    )


def read_file(path: str) -> str:
    file_path = _resolve_path(path)

    if not file_path.exists():
        raise FileNotFoundError(f"File does not exist: {path}")

    if not file_path.is_file():
        raise IsADirectoryError(f"Not a file: {path}")

    return file_path.read_text(encoding="utf-8")


def write_file(path: str, content: str) -> str:
    file_path = _resolve_path(path)

    file_path.parent.mkdir(parents=True, exist_ok=True)
    file_path.write_text(content, encoding="utf-8")

    return f"File written successfully: {path}"


def create_directory(path: str) -> str:
    directory = _resolve_path(path)

    directory.mkdir(parents=True, exist_ok=True)

    return f"Directory created successfully: {path}"


def delete_file(path: str) -> str:
    file_path = _resolve_path(path)

    if not file_path.exists():
        raise FileNotFoundError(f"File does not exist: {path}")

    if not file_path.is_file():
        raise IsADirectoryError(f"Not a file: {path}")

    file_path.unlink()

    return f"File deleted successfully: {path}"


def search_files(path: str, query: str) -> list[str]:
    root = _resolve_path(path)

    if not root.exists():
        raise FileNotFoundError(f"Path does not exist: {path}")

    matches = []

    for file_path in root.rglob("*"):
        if not file_path.is_file():
            continue

        try:
            content = file_path.read_text(
                encoding="utf-8",
                errors="ignore",
            )
        except Exception:
            continue

        if query.lower() in content.lower():
            matches.append(str(file_path.relative_to(WORKSPACE_ROOT)))

    return matches