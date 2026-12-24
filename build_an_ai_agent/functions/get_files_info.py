import os

from openai.types.chat import ChatCompletionToolUnionParam

from functions.is_in_working_dir import is_in_working_dir

schema_get_files_info: ChatCompletionToolUnionParam = {
    "type": "function",
    "function": {
        "name": "get_files_info",
        "description": "Lists files in a specified directory relative to the working directory, providing file size and directory status",
        "parameters": {
            "type": "object",
            "properties": {
                "directory": {
                    "type": "string",
                    "description": "Directory path to list files from, relative to the working directory (default is the working directory itself)",
                },
            },
        },
    },
}


def get_files_info(working_dir: str, dir: str = ".") -> str:
    success, result = is_in_working_dir(working_dir, dir, "list")
    if not success:
        return result

    target_dir = result

    file_info: list[str] = []
    try:
        if not os.path.isdir(target_dir):
            return f'Error: "{dir}" is not a directory'

        for name in os.listdir(target_dir):
            path = os.path.join(target_dir, name)
            size = os.path.getsize(path)
            is_dir = os.path.isdir(path)
            file_info.append(f"{name}: file_size={size} bytes, is_dir={is_dir}")
    except Exception as e:
        return f"Error: Failed to retrieve directory content information. {e}"

    return "  - " + "\n  - ".join(file_info)
