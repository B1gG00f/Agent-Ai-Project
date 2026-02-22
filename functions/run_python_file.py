import os
import subprocess

from google.genai import types

def run_python_file(working_directory, file_path, args=None):
        try:
            abs_working_directory =  os.path.abspath(working_directory)
            target_directory = os.path.normpath(os.path.join(abs_working_directory, file_path))
            valid_target = os.path.commonpath([abs_working_directory, target_directory]) == abs_working_directory

            if not valid_target:
                return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
            
            if not os.path.isfile(target_directory):
                return f'Error: "{file_path}" does not exist or is not a regular file'

            if not target_directory.endswith(".py"):
                return f'Error: "{file_path}" is not a Python file'

            command = ["python", target_directory]
            
            if args:
                command.extend(args)
            
            completed_command = subprocess.run(command, capture_output=True, timeout=30, text=True, cwd=abs_working_directory)

            output_list = []
            if completed_command.returncode != 0:
                output_list.append(f"Process exited with code {completed_command.returncode}")
            if not completed_command.stdout and not completed_command.stderr:
                output_list.append(f"No output produced")
            if completed_command.stdout:
                output_list.append(f"STDOUT:\n{completed_command.stdout}")
            if completed_command.stderr:
                output_list.append(f"STDERR:\n{completed_command.stderr}")
            completed_output = "\n".join(output_list)
            return completed_output
        except Exception as e:
            return f"Error: executing Python file: {e}"

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Executes specified python file",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to specified python file",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(type=types.Type.STRING),
                description="List of arguments passed to specified python file"
            ),
        },
        required=["file_path"]
    ),
)