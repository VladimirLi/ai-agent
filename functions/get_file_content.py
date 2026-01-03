import os

from google.genai import types

from config import MAX_CHARS_TO_READ
from functions.decorators import create_error_handler
from functions.utils import validate_path


@create_error_handler()
def get_file_content(working_directory, file_path):
    target_file, error = validate_path(working_directory, file_path)
    if error:
        return error

    if os.path.isdir(target_file):
        return f'Error: File not found or is not a regular file: "{file_path}"'

    with open(target_file, "r") as f:
        content = f.read(MAX_CHARS_TO_READ)
        if f.read(1):
            content += (
                f'[...File "{file_path}" truncated at {MAX_CHARS_TO_READ} characters]'
            )
        return content


schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Get the content of a specified file relative to the working directory",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path to the file to get content from",
            ),
        },
    ),
)
