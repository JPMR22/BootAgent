import os
import subprocess

schema_run_python_file = {
    "type": "function",
    "function": {
        "name": "run_python_file",
        "description": "Reads and executes a specified python script, with optional additional arguments, and returns the result of the execution with additional data as a string",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Directory path to find the file to execute, relative to the working directory",
                },
                "args": {
                    "type": "array",
                    "items": {
                        "type": "string",
                    },
                    "description": "Optional command-line arguments to pass to the script",
                },
            },
            "required": ["file_path"],
        },
    },
}

def run_python_file(working_directory: str, file_path: str, args: list[str] | None = None) -> str:
    try:
        abspath = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(abspath, file_path))
        valid_target_file = os.path.commonpath([abspath, target_file]) == abspath

        if not valid_target_file:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

        if not os.path.isfile(target_file):
            return f'Error: "{file_path}" does not exist or is not a regular file'

        if not target_file.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'

        command: list[str] = ["python", target_file]

        if args:
            command.extend(args)

        complete = subprocess.run(command, capture_output=True, text=True, timeout=30, cwd=abspath)

        result: list[str] = []

        if complete.returncode != 0:
            result.append(f"Process exited with code {complete.returncode}")
        if not complete.stdout and not complete.stderr:
            result.append("No output produced")
        else:
            if complete.stdout:
                result.append(f"STDOUT: {complete.stdout}")
            if complete.stderr:
                result.append(f"STDERR: {complete.stderr}")

        return "\n".join(result)
        
    except Exception as e:
        return f"Error: executing Python file: {e}"