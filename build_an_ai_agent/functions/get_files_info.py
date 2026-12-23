import os


def get_files_info(working_dir: str, dir: str = ".") -> str:
    try:
        abs_working_dir = os.path.abspath(working_dir)
        target_dir = os.path.normpath(os.path.join(abs_working_dir, dir))

        if not os.path.isdir(target_dir):
            return f'Error: "{dir}" is not a directory'

        is_target_dir_valid = (
            os.path.commonpath([abs_working_dir, target_dir]) == abs_working_dir
        )

        if not is_target_dir_valid:
            return f'Error: Cannot list "{dir}" as it is outside the permitted working directory'

        # return f'Success: "{dir}" is within the working directory'
    except Exception as e:
        return f"Error: Failed to validate directory. {e}"

    file_info: list[str] = []
    try:
        for name in os.listdir(target_dir):
            path = os.path.join(target_dir, name)
            size = os.path.getsize(path)
            is_dir = os.path.isdir(path)
            file_info.append(f"{name}: file_size={size} bytes, is_dir={is_dir}")
    except Exception as e:
        return f"Error: Failed to retrieve directory content information. {e}"

    return "  - " + "\n  - ".join(file_info)
