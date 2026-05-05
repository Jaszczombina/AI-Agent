import os


def get_files_info(working_directory, directory="."):
    absolute_path = os.path.abspath(working_directory)
    target_dir = os.path.normpath(os.path.join(absolute_path, directory))
    valid_target_dir = os.path.commonpath([absolute_path, target_dir]) == absolute_path

    if not os.path.isdir(target_dir):
        return f"Result for '{directory}' directory:\n" + f"    Error: '{directory}' is not a directory"

    elif not valid_target_dir:
        return f"Result for '{directory}' directory:\n" + f"    Error: Cannot list '{directory}' as it is outside the permitted working directory"
    
    elif valid_target_dir:
        items = []
        for item in os.listdir(target_dir):
            items.append(f'  - {item}: file_size={os.path.getsize(os.path.join(target_dir, item))} bytes, is_dir={os.path.isdir(os.path.join(target_dir, item))}')
        return f"Result for '{directory}' directory:\n" + "\n".join(items)