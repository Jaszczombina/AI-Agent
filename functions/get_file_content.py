from config import *
import os
from google import genai
from google.genai import types



schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Lists truncated content of a specific file relative to the working directory based on character limit",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        required=["file_path"],
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path of a file to list the content of",
            ),
        },
    ),
)


def get_file_content(working_directory, file_path):
    absolute_path = os.path.abspath(working_directory)
    target_file = os.path.normpath(os.path.join(absolute_path, file_path))
    valid_target_file = os.path.commonpath([absolute_path, target_file]) == absolute_path

    if not valid_target_file:
        return f"Error: Cannot read '{file_path}' as it is outside the permitted working directory"

    elif not os.path.isfile(target_file):
        return f'Error: File not found or is not a regular file: "{file_path}"'


    elif valid_target_file:
        with open(target_file, "r") as f:
            file_content_string = f.read(MAX_CHARACTERS)
            if f.read(1):
                file_content_string += f'[...File "{file_path}" truncated at {MAX_CHARACTERS} characters]'
            return file_content_string
