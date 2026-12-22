import os

def get_file_content(working_directory: str, file_path: str) -> str:
    try:
        abspath = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(abspath, file_path))
        valid_target_file = os.path.commonpath([abspath, target_file]) == abspath

        if not valid_target_file:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'

        if not os.path.isfile(target_file):
            return f'Error: File not found or is not a regular file: "{file_path}"'

        with open(target_file, 'r') as f:
            content_string = f.read(int(os.environ.get("MAX_CHARS", 10000)))
            if f.read(1):
                content_string += f'[...File "{file_path} truncated at {os.environ.get("MAX_CHARS", 10000)} characters]'
        return content_string
    except Exception as e:
        return f"Error: {e}"