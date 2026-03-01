"""Git utilities for GitSmart"""

import subprocess
from pathlib import Path
from typing import List, Optional, Tuple


class GitUtils:
    """Utility class for git operations"""
    
    @staticmethod
    def is_git_repo(path: Optional[Path] = None) -> bool:
        """Check if current directory is a git repository"""
        try:
            subprocess.run(
                ["git", "rev-parse", "--git-dir"],
                cwd=path,
                capture_output=True,
                check=True
            )
            return True
        except (subprocess.CalledProcessError, FileNotFoundError):
            return False
    
    @staticmethod
    def get_staged_files() -> List[str]:
        """Get list of staged files"""
        try:
            result = subprocess.run(
                ["git", "diff", "--cached", "--name-only"],
                capture_output=True,
                text=True,
                check=True
            )
            return result.stdout.strip().split("\n") if result.stdout.strip() else []
        except subprocess.CalledProcessError:
            return []
    
    @staticmethod
    def get_staged_diff() -> str:
        """Get diff of staged changes"""
        try:
            result = subprocess.run(
                ["git", "diff", "--cached"],
                capture_output=True,
                text=True,
                check=True
            )
            return result.stdout
        except subprocess.CalledProcessError:
            return ""
    
    @staticmethod
    def get_recent_commits(n: int = 5) -> List[dict]:
        """Get recent commits"""
        try:
            result = subprocess.run(
                ["git", "log", f"-{n}", "--pretty=format:%H|%s|%an|%ad", "--date=short"],
                capture_output=True,
                text=True,
                check=True
            )
            commits = []
            for line in result.stdout.strip().split("\n"):
                if line:
                    parts = line.split("|")
                    if len(parts) >= 4:
                        commits.append({
                            "hash": parts[0],
                            "message": parts[1],
                            "author": parts[2],
                            "date": parts[3]
                        })
            return commits
        except subprocess.CalledProcessError:
            return []
    
    @staticmethod
    def get_current_branch() -> str:
        """Get current branch name"""
        try:
            result = subprocess.run(
                ["git", "branch", "--show-current"],
                capture_output=True,
                text=True,
                check=True
            )
            return result.stdout.strip()
        except subprocess.CalledProcessError:
            return "unknown"
    
    @staticmethod
    def get_repo_stats() -> dict:
        """Get repository statistics"""
        stats = {
            "total_commits": 0,
            "branches": [],
            "contributors": [],
            "files_changed_recently": 0
        }
        
        try:
            # Total commits
            result = subprocess.run(
                ["git", "rev-list", "--count", "HEAD"],
                capture_output=True,
                text=True,
                check=True
            )
            stats["total_commits"] = int(result.stdout.strip())
            
            # Branches
            result = subprocess.run(
                ["git", "branch", "-a"],
                capture_output=True,
                text=True,
                check=True
            )
            stats["branches"] = [b.strip().strip("* ") for b in result.stdout.strip().split("\n") if b.strip()]
            
            # Contributors
            result = subprocess.run(
                ["git", "shortlog", "-sn", "HEAD"],
                capture_output=True,
                text=True,
                check=True
            )
            stats["contributors"] = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
            
            # Files changed in last week
            result = subprocess.run(
                ["git", "diff", "--name-only", "@{7.days.ago}"],
                capture_output=True,
                text=True,
                check=True
            )
            stats["files_changed_recently"] = len(set(result.stdout.strip().split("\n"))) if result.stdout.strip() else 0
            
        except subprocess.CalledProcessError:
            pass
        
        return stats
    
    @staticmethod
    def execute_commit(message: str) -> Tuple[bool, str]:
        """Execute git commit with message"""
        try:
            result = subprocess.run(
                ["git", "commit", "-m", message],
                capture_output=True,
                text=True,
                check=True
            )
            return True, result.stdout
        except subprocess.CalledProcessError as e:
            return False, e.stderr
    
    @staticmethod
    def get_file_content(filepath: str, staged: bool = True) -> str:
        """Get content of a file"""
        try:
            if staged:
                result = subprocess.run(
                    ["git", "show", f":{filepath}"],
                    capture_output=True,
                    text=True,
                    check=True
                )
            else:
                with open(filepath, 'r') as f:
                    return f.read()
            return result.stdout
        except Exception:
            return ""


# Global instance
git_utils = GitUtils()