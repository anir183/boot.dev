import os

from functions.is_in_working_dir import is_in_working_dir


def write_file(working_dir: str, file_path: str, content: str) -> str:
    success, result = is_in_working_dir(working_dir, file_path, "write to")
    if not success:
        return result

    target_file_path = result

    try:
        if os.path.isdir(target_file_path):
            return f'Error: Cannot write to "{file_path}" as it is a directory'

        os.makedirs(os.path.dirname(target_file_path), exist_ok=True)

        with open(target_file_path, "w") as f:
            write_len = f.write(content)
            if write_len != len(content):
                return "Error: Failed to write entire content."

    except Exception as e:
        return f"Error: Failed to write to file. {e}"

    return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
