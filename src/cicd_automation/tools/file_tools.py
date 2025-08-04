from crewai.tools import BaseTool

class ReadFileTool(BaseTool):
    name: str = "Read File Tool"
    description: str = "Reads the content of a specified file. The input must be the file path."

    def _run(self, file_path: str) -> str:
        """Reads a file and returns its contents."""
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                return f.read()
        except Exception as e:
            return f"Error reading file: {e}"

class WriteFileTool(BaseTool):
    name: str = "Write File Tool"
    description: str = "Writes content to a specified file. The input must be a string with the file path and content, separated by a comma."

    def _run(self, data: str) -> str:
        """Writes content to a file."""
        try:
            file_path, content = data.split(',', 1)
            # a+ mode will create the file if it does not exist
            with open(file_path.strip(), 'a+', encoding='utf-8') as f:
                f.write(content.strip())
            return f"File '{file_path.strip()}' has been written successfully."
        except Exception as e:
            return f"Error writing file: {e}"

