import os
import subprocess
from google.genai import types

def run_python_file(working_directory, file_path, args=[]):
    abs_work = os.path.abspath(working_directory)
    abs_target = os.path.abspath(os.path.join(working_directory, file_path))

    try:
        if abs_target.startswith(abs_work):
            if not os.path.exists(abs_target):
                return f'Error: File "{file_path}" not found.'
            if not abs_target.endswith('.py'):
                return f'Error: File "{file_path}" is not a Python file.'            
            cmd = ['python', abs_target] + args
            result = subprocess.run(cmd, capture_output=True, text=True, cwd=abs_work, timeout=30)
            if result.returncode == 0:
                return f'Successfully ran "{file_path}". STDOUT:\n{result.stdout}\n STDERR:\n{result.stderr}'
            elif result.returncode != 0:
                return f'Process exited with code {result.returncode}.'
            elif result.returncode == 0 and not result.stdout and not result.stderr:
                return f'No output produced.'
            else:
                return f'Error running "{file_path}". Return code: {result.returncode}'
        else:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
    except Exception as e:
        return f"Error: executing Python file: {e}"

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Executes a specified Python file within the working directory and returns its output.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path to the Python file to execute, relative to the working directory.",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(
                    type=types.Type.STRING,
                ),
                description="A list of arguments to pass to the Python file when executing it.",
            ),
        },
    ),
)