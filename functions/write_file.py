import os

from google.genai import types

from functions.decorators import create_error_handler
from functions.utils import validate_path


@create_error_handler()
def write_file(working_directory, file_path, content):
    target_file, error = validate_path(working_directory, file_path)
    if error:
        return error

    if os.path.isdir(target_file):
        return f'Error: Cannot write to "{file_path}" as it is a directory'

    parent_dir = os.path.dirname(target_file)
    os.makedirs(parent_dir, exist_ok=True)

    with open(target_file, "w") as f:
        f.write(content)

    return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'


schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Write the content to file relative to the working directory, overwriting the file content",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path to the file to write to",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="The content to write to the file",
            ),
        },
    ),
)
