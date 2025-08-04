import os
import git
from crewai.tools import BaseTool

class GitRepoClonerTool(BaseTool):
    name: str = "Git Repository Cloner Tool"
    description: str = "Clones a git repository to a specified local path. Input must be the repository URL."

    def _run(self, repo_url: str) -> str:
        # Sanitize the repo name to create a valid folder name
        repo_name = repo_url.split('/')[-1].replace('.git', '')
        local_path = os.path.join("./cloned_repos", repo_name)

        if not os.path.exists(local_path):
            try:
                git.Repo.clone_from(repo_url, local_path)
                return f"Successfully cloned repository to {local_path}"
            except Exception as e:
                return f"Error cloning repository: {e}"
        else:
            return f"Repository already exists at {local_path}"