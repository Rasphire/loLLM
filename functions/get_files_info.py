# loLLM/functions/get_files_info.py
import os
import time
from google import genai
from google.genai import types

def get_files_info(working_directory, directory="."):
    files_info = []
    abs_work = os.path.abspath(working_directory)
    abs_target = os.path.abspath(os.path.join(working_directory, directory))
    
    try:
        if abs_target.startswith(abs_work):
            if os.path.isdir(abs_target):
                for entry in os.scandir(abs_target):
                    file_info = f"- {entry.name}: file_size={os.path.getsize(entry.path)} bytes, is_dir={entry.is_dir()}"
                    files_info.append(file_info)
            else: 
                return f'Error: "{directory}" is not a directory'
        else:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
    except Exception as e:
        return f"Error: {e}"
    
    return "\n".join(files_info)

schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in the specified directory along with their sizes, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="The directory to list files from, relative to the working directory. If not provided, lists files in the working directory itself.",
            ),
        },
    ),
)