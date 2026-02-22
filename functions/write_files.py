import os

from google.genai import types

def write_file(working_directory, file_path, content):
    try:
        abs_working_directory =  os.path.abspath(working_directory)
        target_directory = os.path.normpath(os.path.join(abs_working_directory, file_path))
        valid_target = os.path.commonpath([abs_working_directory, target_directory]) == abs_working_directory

        if not valid_target:
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'

        if os.path.isdir(target_directory):
            return f'Error: Cannot write to "{file_path}" as it is a directory'

        parent_dir = os.path.dirname(target_directory)
        
        if parent_dir:
            os.makedirs(parent_dir, exist_ok=True)
        with open(target_directory, "w") as f:
            f.write(content)
        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    except Exception as e:
        return f"Error: writing to file: {e}"


schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Adds to, or overwrites the contents of a specified file, or creates it if it does not already exist",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to file that will be created, added to, or overwritten.",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="Content that will be added to the specified file"
            ),
        },
    required=["file_path", "content"]
    ),
)