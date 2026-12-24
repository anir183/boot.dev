import os

from config import MAX_CHARS
from functions.is_in_working_dir import is_in_working_dir


def get_file_content(working_dir: str, file_path: str) -> str:
    success, result = is_in_working_dir(working_dir, file_path, "read")
    if not success:
        return result

    target_file_path = result

    file_content_string: str = ""
    try:
        if not os.path.isfile(target_file_path):
            return f'Error: File not found or is not a regular file: "{file_path}"'

        with open(target_file_path, "r") as f:
            file_content_string = f.read(MAX_CHARS)
            if f.read(1):
                file_content_string += (
                    f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
                )
    except Exception as e:
        return f"Error: Failed to read file content. {e}"

    return file_content_string
