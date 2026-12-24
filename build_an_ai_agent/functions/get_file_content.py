import os

from openai.types.chat import ChatCompletionToolUnionParam

from config import MAX_CHARS
from functions.is_in_working_dir import is_in_working_dir

schema_get_file_content: ChatCompletionToolUnionParam = {
    "type": "function",
    "function": {
        "name": "get_file_content",
        "description": "Reads the content of a file relative to the working directory upto a maximum of 10,000 characters.",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "File path to read from, relative to the working directory",
                },
            },
            "required": ["file_path"],
        },
    },
}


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
