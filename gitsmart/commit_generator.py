"""Commit message generation for GitSmart"""

from .ai_provider import get_provider
from .git_utils import git_utils


class CommitGenerator:
    """Generate AI-powered commit messages"""
    
    def __init__(self, provider=None):
        self.provider = provider or get_provider()
    
    def generate_commit_message(self, context: str = "", style: str = "conventional") -> str:
        """Generate a commit message based on staged changes"""
        diff = git_utils.get_staged_diff()
        
        if not diff:
            return "No staged changes found. Stage files with 'git add' first."
        
        # Truncate diff if too long
        if len(diff) > 8000:
            diff = diff[:8000] + "\n... (truncated)"
        
        files = git_utils.get_staged_files()
        files_str = ", ".join(files[:10])
        if len(files) > 10:
            files_str += f" and {len(files) - 10} more files"
        
        prompt = f"""Analyze the following git diff and generate a commit message.

Files changed: {files_str}

Git diff:
```
{diff}
```

Additional context: {context if context else "None provided"}

Generate a commit message following the {style} commit style.

For conventional commits, use format: type(scope): description

Types:
- feat: A new feature
- fix: A bug fix
- docs: Documentation only changes
- style: Code style changes (formatting, semicolons, etc)
- refactor: Code refactoring
- perf: Performance improvements
- test: Adding or updating tests
- chore: Build process or auxiliary tool changes

Provide ONLY the commit message, no explanations or quotes."""

        message = self.provider.generate_text(prompt, max_tokens=200)
        return message
    
    def suggest_commit_messages(self, context: str = "", count: int = 3) -> list:
        """Generate multiple commit message suggestions"""
        diff = git_utils.get_staged_diff()
        
        if not diff:
            return ["No staged changes found. Stage files with 'git add' first."]
        
        if len(diff) > 8000:
            diff = diff[:8000] + "\n... (truncated)"
        
        files = git_utils.get_staged_files()
        files_str = ", ".join(files[:10])
        
        prompt = f"""Analyze the following git diff and generate {count} different commit message options.

Files changed: {files_str}

Git diff:
```
{diff}
```

Context: {context if context else "None provided"}

Provide {count} commit message options in different styles:
1. Conventional commit (type(scope): description)
2. Descriptive/verbose
3. Brief/concise

Format your response as:
1. [First option]
2. [Second option]
3. [Third option]"""

        response = self.provider.generate_text(prompt, max_tokens=300)
        
        # Parse the response into a list
        lines = response.strip().split("\n")
        suggestions = []
        for line in lines:
            line = line.strip()
            if line and (line[0].isdigit() or line.startswith("-")):
                # Remove numbering/bullets
                suggestion = line.lstrip("123456789.-)[] ")
                if suggestion:
                    suggestions.append(suggestion)
        
        return suggestions if suggestions else [response]