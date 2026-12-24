import os


def is_in_working_dir(working_dir: str, path: str, op: str = "access") -> tuple[bool, str]:
    try:
        abs_working_dir = os.path.abspath(working_dir)
        target_path = os.path.normpath(os.path.join(abs_working_dir, path))

        is_target_path_valid = (
            os.path.commonpath([abs_working_dir, target_path]) == abs_working_dir
        )

        if not is_target_path_valid:
            return False, f'Error: Cannot {op} "{path}" as it is outside the permitted working directory'

        return True, target_path
    except Exception as e:
        return False, f"Error: Failed to validate path. {e}"
