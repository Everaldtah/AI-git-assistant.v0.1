"""Branch naming suggestions for GitSmart"""

from .ai_provider import get_provider
from .git_utils import git_utils


class BranchSuggester:
    """Generate intelligent branch name suggestions"""
    
    BRANCH_TYPES = ["feature", "bugfix", "hotfix", "docs", "refactor", "test", "chore"]
    
    def __init__(self, provider=None):
        self.provider = provider or get_provider()
    
    def suggest_branch_names(self, feature: str = "", count: int = 5) -> list:
        """Suggest branch names based on feature description or staged changes"""
        
        if not feature:
            # Try to infer from staged changes
            files = git_utils.get_staged_files()
            if files:
                files_str = ", ".join(files[:5])
                context = f"Files being changed: {files_str}"
            else:
                context = "No specific feature or staged changes provided"
        else:
            context = f"Feature: {feature}"
        
        prompt = f"""Generate {count} branch name suggestions for a git branch.

{context}

Standard branch naming conventions:
- feature/description (new features)
- bugfix/description (bug fixes)
- hotfix/description (urgent fixes)
- docs/description (documentation)
- refactor/description (code refactoring)
- test/description (tests)
- chore/description (maintenance)

Guidelines:
- Use lowercase letters
- Use hyphens as separators
- Keep it concise but descriptive
- Include ticket/issue number if applicable (e.g., feature/JIRA-123-login)

Provide exactly {count} suggestions in this format:
1. type/description
2. type/description
etc.

Only provide the branch names, no explanations."""

        response = self.provider.generate_text(prompt, max_tokens=300)
        
        # Parse suggestions
        lines = response.strip().split("\n")
        suggestions = []
        for line in lines:
            line = line.strip()
            # Remove numbering and clean up
            if line:
                # Remove common prefixes like "1. ", "- ", etc.
                for prefix in ["1.", "2.", "3.", "4.", "5.", "-", "•", "*"]:
                    if line.startswith(prefix):
                        line = line[len(prefix):].strip()
                        break
                if line and "/" in line:
                    suggestions.append(line)
        
        return suggestions[:count] if suggestions else ["feature/update"]
    
    def analyze_branch_name(self, branch_name: str) -> str:
        """Analyze if a branch name follows best practices"""
        prompt = f"""Analyze this git branch name: "{branch_name}"

Evaluate:
1. Does it follow naming conventions?
2. Is it descriptive enough?
3. Does it include the appropriate type prefix?
4. Are there any issues or improvements?

Provide brief feedback and suggestions if improvements are needed."""

        return self.provider.generate_text(prompt, max_tokens=200)