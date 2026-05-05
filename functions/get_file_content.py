from config import *
import os

def get_file_content(working_directory, file_path):
    absolute_path = os.path.abspath(working_directory)
    target_file = os.path.normpath(os.path.join(absolute_path, file_path))
    valid_target_file = os.path.commonpath([absolute_path, target_file]) == absolute_path

    if not os.path.isfile(target_file):
        return f'Error: File not found or is not a regular file: "{file_path}"'
    
    elif not valid_target_file:
        return f"Error: Cannot read '{file_path}' as it is outside the permitted working directory"

    elif valid_target_file:
        with open(target_file, "r") as f:
            file_content_string = f.read(MAX_CHARACTERS)
            if f.read(1):
                file_content_string += f'[...File "{file_path}" truncated at {MAX_CHARACTERS} characters]'
            return file_content_string
