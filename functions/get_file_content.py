import os

from config import MAX_CHARS
from google.genai import types

def get_file_content(working_directory, file_path):
    try:
        abs_working_directory =  os.path.abspath(working_directory)
        target_directory = os.path.normpath(os.path.join(abs_working_directory, file_path))
        valid_target = os.path.commonpath([abs_working_directory, target_directory]) == abs_working_directory

        if valid_target != True:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'

        if os.path.isfile(target_directory) == False:
            return f'Error: File not found or is not a regular file: "{file_path}"'
        
        more_characters = f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
        with open(target_directory, "r") as f:
            file_content_string = f.read(MAX_CHARS)
            if f.read(1):
                file_content_string += more_characters
        return file_content_string
    except Exception as e:
        return f"Error: retrieving file content: {e}"

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Reads and prints contents of a given file",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path pointing to the file that will be read and have its contents printed",
            ),
        },
        required=["file_path"]
    ),
)