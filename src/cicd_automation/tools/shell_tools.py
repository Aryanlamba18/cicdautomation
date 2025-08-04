import subprocess
from crewai.tools import BaseTool

class ShellTool(BaseTool):
    name: str = "Terminal"
    description: str = "Executes a shell command. Input must be the command string."

    def _run(self, command: str) -> str:
        """Executes a shell command and returns the output."""
        try:
            result = subprocess.run(
                command,
                shell=True,
                text=True,
                capture_output=True,
                check=False  # Set to False to capture stderr on non-zero exit codes
            )
            stdout = result.stdout if result.stdout else "No standard output."
            stderr = result.stderr if result.stderr else "No standard error."
            return f"STDOUT:\n{stdout}\n\nSTDERR:\n{stderr}"
        except Exception as e:
            return f"An error occurred while executing the command: {e}"

