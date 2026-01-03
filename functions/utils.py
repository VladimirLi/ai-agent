import os


def validate_path(working_directory, path, err_formatter=None):
    """
    Validates that a path is within the permitted working directory.

    Args:
        working_directory: The permitted working directory
        path: The relative path to validate

    Returns:
        tuple: (target_path: str|None, error_message: str|None)
               If error_message is not None, there was an error and target_path will be None.
    """
    working_dir_abspath = os.path.abspath(working_directory)
    target_path = os.path.normpath(os.path.join(working_dir_abspath, path))

    if os.path.commonpath([working_dir_abspath, target_path]) != working_dir_abspath:
        err_str = (
            f'Error: Cannot access "{path}" as it is outside the permitted working directory'
            if err_formatter is None
            else err_formatter(path)
        )
        return None, err_str

    return target_path, None
