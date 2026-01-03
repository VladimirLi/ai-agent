def create_error_handler(err_prefix="Error: "):
    def error_handler(func):
        def wrapper(*args, **kwargs):
            try:
                return func(*args, **kwargs)
            except Exception as e:
                return f"{err_prefix}{e}"

        return wrapper

    return error_handler
