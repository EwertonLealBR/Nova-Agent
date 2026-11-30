import subprocess


def execute_command(
    command: str,
    cwd: str = ".",
    timeout: int = 120,
) -> str:
    result = subprocess.run(
        command,
        shell=True,
        cwd=cwd,
        capture_output=True,
        text=True,
        timeout=timeout,
    )

    output = []

    if result.stdout:
        output.append(result.stdout.strip())

    if result.stderr:
        output.append(result.stderr.strip())

    output_text = "\n".join(output)

    if result.returncode != 0:
        return (
            f"Command failed with exit code {result.returncode}\n"
            f"{output_text}"
        )

    return output_text or "Command completed successfully."