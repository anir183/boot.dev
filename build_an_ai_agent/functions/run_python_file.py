import os
import subprocess

from functions.is_in_working_dir import is_in_working_dir


def run_python_file(
    working_dir: str, file_path: str, args: list[str] | None = None
) -> str:
    if not file_path.endswith(".py"):
        return f'Error: "{file_path}" is not a Python file'

    success, result = is_in_working_dir(working_dir, file_path, "execute")
    if not success:
        return result

    target_file_path = result

    output: str = ""
    try:
        if not os.path.isfile(target_file_path):
            return f'Error: "{file_path}" does not exist or is not a regular file'

        command = ["python", target_file_path]
        if args is not None and len(args) > 0:
            command.extend(args)

        completed_process = subprocess.run(
            args=command,
            cwd=os.path.abspath(working_dir),
            capture_output=True,
            text=True,
            timeout=30
        )

        if completed_process.returncode != 0:
            output += f"Process exited with code {completed_process.returncode}\n"

        if len(completed_process.stderr) <= 0 and len(completed_process.stdout) <= 0:
            output += f"No output produced\n"

        if len(completed_process.stderr) > 0:
            output += f"STDERR: {completed_process.stderr}"

        if len(completed_process.stdout) > 0:
            output += f"STDOUT: {completed_process.stdout}"
    except Exception as e:
        return f"Error: Executing python file. {e}"

    return output
