import os
import subprocess
from google import genai
from google.genai import types



schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Runs a python file in the working directory and prints the output",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        required=["file_path"],
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path of a python file to run"
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                description="Optional additional arguments for the function to run with the python file",
                items=types.Schema(type=types.Type.STRING)
            ),
        },
    ),
)


def run_python_file(working_directory, file_path, args=None):
    absolute_path = os.path.abspath(working_directory)
    target_file = os.path.normpath(os.path.join(absolute_path, file_path))
    valid_target_file = os.path.commonpath([absolute_path, target_file]) == absolute_path

    if not valid_target_file:
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

    elif not os.path.isfile(target_file):
        return f'Error: "{file_path}" does not exist or is not a regular file'
    
    elif not file_path.endswith(".py"):
        return f'Error: "{file_path}" is not a Python file'

    elif valid_target_file:
        command = ["python", target_file]
        try:
            if args != None:
                command.extend(args)
            completed_process = subprocess.run(command, capture_output=True, cwd=absolute_path, timeout=30, text=True)
            output_string = ""
            if completed_process.returncode != 0:
                output_string += f"\nProcess exited with code {completed_process.returncode}"
            if completed_process.stdout == "" and completed_process.stderr == "":
                output_string += "\nNo output produced"
            else:
                output_string += f"\nSTDOUT: {completed_process.stdout}\nSTDERR: {completed_process.stderr}"

            return output_string
        except:
            return "Error: Unexpected Error occured (timeout, permission error or else)"
