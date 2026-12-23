import os

from config import MAX_CHARS


def get_file_content(working_dir: str, file_path: str) -> str:
    target_file_path = file_path
    try:
        abs_working_dir = os.path.abspath(working_dir)
        target_file_path = os.path.normpath(os.path.join(abs_working_dir, file_path))

        if not os.path.isfile(target_file_path):
            return f'Error: File not found or is not a regular file: "{file_path}"'

        is_target_dir_valid = (
            os.path.commonpath([abs_working_dir, target_file_path]) == abs_working_dir
        )

        if not is_target_dir_valid:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'

        # return f'Success: "{dir}" is within the working directory'
    except Exception as e:
        return f"Error: Failed to validate file. {e}"

    file_content_string: str = ""
    try:
        with open(target_file_path, "r") as f:
            file_content_string = f.read(MAX_CHARS)
            if f.read(1):
                file_content_string += (
                    f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
                )
    except Exception as e:
        return f"Error: Failed to read file content. {e}"

    return file_content_string
