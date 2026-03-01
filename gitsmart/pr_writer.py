"""PR description generation for GitSmart"""

from .ai_provider import get_provider
from .git_utils import git_utils


class PRWriter:
    """Generate AI-powered PR descriptions"""
    
    def __init__(self, provider=None):
        self.provider = provider or get_provider()
    
    def generate_pr_description(self, base_branch: str = "main") -> str:
        """Generate a PR description based on commits in current branch"""
        current_branch = git_utils.get_current_branch()
        commits = git_utils.get_recent_commits(10)
        
        if not commits:
            return "No commits found in current branch."
        
        commits_text = "\n".join([
            f"- {c['hash'][:7]}: {c['message']} (by {c['author']})"
            for c in commits
        ])
        
        prompt = f"""Generate a professional Pull Request description.

Current branch: {current_branch}
Base branch: {base_branch}

Recent commits:
{commits_text}

Generate a PR description with the following sections:

## Summary
Brief overview of what this PR does (2-3 sentences)

## Changes
- List of key changes (bullet points)

## Testing
- How to test these changes

## Related Issues
- Any related issue numbers (if applicable)

## Notes for Reviewers
- Any specific things reviewers should focus on

Format in Markdown."""

        return self.provider.generate_text(prompt, max_tokens=800)
    
    def generate_changelog_entry(self) -> str:
        """Generate a changelog entry for the current changes"""
        commits = git_utils.get_recent_commits(5)
        
        if not commits:
            return "No commits found."
        
        commits_text = "\n".join([
            f"- {c['message']}"
            for c in commits
        ])
        
        prompt = f"""Generate a changelog entry based on these commits:

{commits_text}

Categorize changes into:
- Added (new features)
- Changed (changes to existing functionality)
- Deprecated (soon-to-be removed features)
- Removed (removed features)
- Fixed (bug fixes)
- Security (security improvements)

Format:
## [Version] - YYYY-MM-DD

### Added
- ...

### Changed
- ...

etc."""

        return self.provider.generate_text(prompt, max_tokens=500)