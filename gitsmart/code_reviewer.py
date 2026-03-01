"""AI-powered code review for GitSmart"""

from .ai_provider import get_provider
from .git_utils import git_utils


class CodeReviewer:
    """AI-powered code review"""
    
    def __init__(self, provider=None):
        self.provider = provider or get_provider()
    
    def review_changes(self, files: list = None, staged: bool = True) -> str:
        """Review code changes"""
        if files:
            # Review specific files
            files_to_review = files
        else:
            # Review staged files
            files_to_review = git_utils.get_staged_files()
        
        if not files_to_review:
            return "No files to review. Stage files with 'git add' first."
        
        # Get diff content
        diff = git_utils.get_staged_diff()
        if not diff:
            return "No changes found to review."
        
        # Truncate if too long
        if len(diff) > 10000:
            diff = diff[:10000] + "\n... (diff truncated for review)"
        
        prompt = f"""Perform a code review on the following git diff.

Files being reviewed: {', '.join(files_to_review[:10])}

```diff
{diff}
```

Provide a comprehensive code review covering:

## 🔍 Overview
Brief summary of what the changes do

## ✅ Strengths
What's done well in this code

## ⚠️ Issues & Concerns
- Potential bugs or logic errors
- Security concerns
- Performance issues
- Code style issues

## 💡 Suggestions for Improvement
Specific recommendations to improve the code

## 📋 Checklist
- [ ] Code follows project conventions
- [ ] No obvious security vulnerabilities
- [ ] Performance is acceptable
- [ ] Error handling is adequate
- [ ] Tests are included/updated

Overall: [APPROVE / REQUEST_CHANGES / COMMENT] with brief justification."""

        return self.provider.generate_text(prompt, max_tokens=1200)
    
    def check_security_issues(self) -> str:
        """Specifically check for security issues in changes"""
        diff = git_utils.get_staged_diff()
        
        if not diff:
            return "No changes to review."
        
        prompt = f"""Perform a security-focused code review on this diff.

```diff
{diff[:8000]}
```

Look for:
1. Hardcoded secrets (API keys, passwords, tokens)
2. SQL injection vulnerabilities
3. XSS vulnerabilities
4. Insecure file operations
5. Unsafe eval/exec usage
6. Sensitive data exposure
7. Authentication/authorization issues

Report any security findings with:
- Severity (Critical/High/Medium/Low)
- Location (file and line)
- Issue description
- Recommended fix

If no issues found, confirm the code appears secure."""

        return self.provider.generate_text(prompt, max_tokens=800)
    
    def suggest_refactoring(self, filepath: str) -> str:
        """Suggest refactoring improvements"""
        content = git_utils.get_file_content(filepath)
        
        if not content:
            return f"Could not read file: {filepath}"
        
        # Truncate if too long
        if len(content) > 6000:
            content = content[:6000] + "\n... (truncated)"
        
        prompt = f"""Review this code for refactoring opportunities:

```python
{content}
```

Suggest refactoring improvements for:
1. Code readability and maintainability
2. Design patterns and architecture
3. Function/method extraction
4. Variable naming
5. Comment quality
6. Potential bugs or edge cases

Format as:
- Line X: [Suggestion]
- General: [Architecture/design suggestion]"""

        return self.provider.generate_text(prompt, max_tokens=800)