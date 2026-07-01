import os
from google.genai import types

def get_file_content(working_directory: str, file_path: str) -> str:
    try:
        base = os.path.abspath(working_directory)
        target = os.path.abspath(os.path.join(base, file_path))

       
        if os.path.commonpath([base, target]) != base:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'

        if not os.path.isfile(target):
            return f'Error: File not found or is not a regular file: "{file_path}"'

        MAX_CHARS = 10000

        with open(target, "r", encoding="utf-8") as f:
            content = f.read(MAX_CHARS)

            extra = f.read(1)
            if extra:
                content += f'\n[...File "{file_path}" truncated at {MAX_CHARS} characters]'

        return content

    except Exception as e:
        return f"Error: {e}"


schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Reads a file and returns its contents (max 10000 chars)",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to file relative to working directory",
            ),
        },
    ),
)