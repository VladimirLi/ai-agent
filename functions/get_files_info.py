import os

from google.genai import types

from functions.decorators import create_error_handler
from functions.utils import validate_path


@create_error_handler()
def get_files_info(working_directory, directory="."):
    target_dir, error = validate_path(working_directory, directory)
    if error:
        return error

    if not os.path.isdir(target_dir):
        return f'Error: "{directory}" is not a directory'

    output_lines = []
    for item in os.listdir(target_dir):
        item_path = os.path.join(target_dir, item)
        is_file = os.path.isfile(item_path)
        file_size = os.path.getsize(item_path)
        output_lines.append(
            f"- {item}: file_size={file_size} bytes, is_dir={not is_file}"
        )

    return "\n".join(output_lines)


schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in a specified directory relative to the working directory, providing file size and directory status",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="Directory path to list files from, relative to the working directory (default is the working directory itself)",
            ),
        },
    ),
)
