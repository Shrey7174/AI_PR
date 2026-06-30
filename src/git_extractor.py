import subprocess

def get_git_diff(target_branch: str = "main") -> str:
    """Extracts the git diff between the current branch and the target branch."""
    try:
        result = subprocess.run(
            ["git", "diff", target_branch],
            capture_output=True,
            text=True,
            check=True
        )
        return result.stdout
    except subprocess.CalledProcessError as e:
        print(f"Error executing git diff: {e.stderr}")
        return ""
    except FileNotFoundError:
        print("Git is not installed or not found in the system path.")
        return ""