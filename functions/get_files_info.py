import os

from google.genai import types

def get_files_info(working_directory, directory="."):
    try:
        abs_working_directory =  os.path.abspath(working_directory)
        target_directory = os.path.normpath(os.path.join(abs_working_directory, directory))
        valid_target = os.path.commonpath([abs_working_directory, target_directory]) == abs_working_directory
    
        if valid_target != True:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
    
        if os.path.isdir(target_directory) == False:
            return f'Error: "{directory}" is not a directory'

            
        dir_contents = os.listdir(target_directory)
        contents = []
        for file in dir_contents:
            file_path = os.path.join(target_directory, file)
            is_directory = os.path.isdir(file_path)
            file_size = os.path.getsize(file_path)
            contents.append(f"- {file}: {file_size} bytes, is_dir={is_directory}")
        return "\n".join(contents)

    except Exception as e:
        return f"Error: retrieving files info: {e}"

schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in a specified directory relative to the working directory, providing file size and directory status",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="Directory path to list files from, relative to the working directory (default is the working directory itself)",
            ),
        },
    ),
)
