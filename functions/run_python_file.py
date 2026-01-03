import os
import subprocess

from google.genai import types

from config import RUN_PYTHON_TIMEOUT
from functions.decorators import create_error_handler
from functions.utils import validate_path


@create_error_handler("Error: executing Python file: ")
def run_python_file(working_directory, file_path, args=None):
    target_file, error = validate_path(
        working_directory,
        file_path,
        lambda p: f'Error: Cannot execute "{p}" as it is outside the permitted working directory',
    )
    if error:
        return error

    if not os.path.isfile(target_file):
        return f'Error: "{file_path}" does not exist or is not a regular file'

    is_py_file = file_path.split(".")[-1] == "py"
    if not is_py_file:
        return f'Error: "{file_path}" is not a Python file'

    command = ["python", target_file]
    if args is not None:
        command = command.extend(args)

    resp: subprocess.CompletedProcess = subprocess.run(
        command,
        cwd=os.curdir,
        capture_output=True,
        text=True,
        timeout=RUN_PYTHON_TIMEOUT,
    )

    if resp.returncode != 0:
        return f"Process exited with code {resp.returncode}"
    if resp.stdout is None and resp.stdout is None:
        return "No output produced"
    return f"STDOUT:{resp.stdout}\nSTDERR:{resp.stderr}"


schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Runs a specified python file relative to the working directory",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path to the file to run, must be a python file",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                description="Array of arguments to pass to the python script",
                items=types.Schema(
                    type=types.Type.STRING,
                    description="Individual argument passed tot he python script",
                ),
            ),
        },
    ),
)
