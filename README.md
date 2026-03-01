# AI Git Assistant (gitsmart)

An intelligent CLI tool that uses AI to supercharge your git workflow. Generate smart commit messages, write PR descriptions, get branch naming suggestions, and more - all from your terminal.

![Python](https://img.shields.io/badge/python-3.8+-blue.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)
![Version](https://img.shields.io/badge/version-0.1.0-orange.svg)

## ✨ Features

- 🤖 **Smart Commit Messages** - AI-generated commit messages based on your changes
- 📝 **PR Description Writer** - Auto-generate pull request descriptions from commits
- 🌿 **Branch Naming** - Get intelligent branch name suggestions
- 🔍 **Code Review** - AI-powered code review before pushing
- 📊 **Git Analytics** - Repository insights and statistics
- 🎯 **Command Suggestions** - Natural language to git commands
- 🔧 **Multiple AI Providers** - OpenAI, Anthropic, or local models

## 🚀 Quick Start

### Installation

```bash
# Install from PyPI (coming soon)
pip install gitsmart

# Or install from source
git clone https://github.com/Everaldtah/AI-git-assistant.v0.1.git
cd AI-git-assistant.v0.1
pip install -e .
```

### Configuration

Set your AI provider API key:

```bash
# OpenAI
export OPENAI_API_KEY="your-key-here"

# Anthropic (Claude)
export ANTHROPIC_API_KEY="your-key-here"
```

Or use the config command:

```bash
gitsmart config --provider openai --api-key YOUR_KEY
```

## 📖 Usage

### Generate Commit Message

```bash
# Stage your files, then:
gitsmart commit

# Or with custom context:
gitsmart commit --context "This fixes the login bug"
```

### Write PR Description

```bash
# Generate PR description from current branch commits:
gitsmart pr

# Output to file:
gitsmart pr --output pr-description.md
```

### Suggest Branch Name

```bash
# Based on your changes:
gitsmart branch

# With feature description:
gitsmart branch --feature "add user authentication"
```

### Code Review

```bash
# Review staged changes:
gitsmart review

# Review specific files:
gitsmart review --files src/auth.py src/login.py
```

### Git Command Help

```bash
# Ask in natural language:
gitsmart ask "how do I undo the last commit"

# Get command with explanation:
gitsmart ask "rebase main into my feature branch"
```

### Repository Analytics

```bash
# View repo stats:
gitsmart stats

# Get contribution insights:
gitsmart stats --contributors
```

## 🛠️ Commands Reference

| Command | Description | Options |
|---------|-------------|---------|
| `gitsmart commit` | Generate AI commit message | `--context`, `--dry-run` |
| `gitsmart pr` | Write PR description | `--output`, `--base` |
| `gitsmart branch` | Suggest branch names | `--feature`, `--type` |
| `gitsmart review` | AI code review | `--files`, `--staged` |
| `gitsmart ask` | Natural language git help | - |
| `gitsmart stats` | Repository analytics | `--contributors`, `--timeframe` |
| `gitsmart config` | Configure settings | `--provider`, `--api-key`, `--model` |

## ⚙️ Configuration

### Config File

Configuration is stored in `~/.gitsmart/config.json`:

```json
{
  "provider": "openai",
  "model": "gpt-4",
  "max_tokens": 500,
  "commit_style": "conventional",
  "language": "english"
}
```

### Environment Variables

- `OPENAI_API_KEY` - OpenAI API key
- `ANTHROPIC_API_KEY` - Anthropic API key
- `GITSMART_PROVIDER` - Default AI provider
- `GITSMART_MODEL` - Default model

## 🏗️ Architecture

```
gitsmart/
├── gitsmart/
│   ├── __init__.py
│   ├── cli.py              # Click CLI interface
│   ├── ai_provider.py      # AI provider abstractions
│   ├── git_utils.py        # Git operations
│   ├── commit_generator.py # Commit message logic
│   ├── pr_writer.py        # PR description logic
│   ├── branch_suggester.py # Branch naming logic
│   ├── code_reviewer.py    # Code review logic
│   └── config.py           # Configuration management
├── tests/
├── requirements.txt
├── setup.py
└── README.md
```

## 🧪 Development

```bash
# Clone repo
git clone https://github.com/Everaldtah/AI-git-assistant.v0.1.git
cd AI-git-assistant.v0.1

# Create virtual environment
python -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
pip install -e .

# Run tests
pytest

# Run locally
gitsmart --help
```

## 📝 Example Workflows

### 1. Quick Commit Workflow

```bash
# Make changes to files
vim src/feature.py

# Stage changes
git add src/feature.py

# Generate commit message
gitsmart commit
# Output: "feat: add user authentication module"

# Commit is automatically executed
```

### 2. PR Creation Workflow

```bash
# Create feature branch
gitsmart branch --feature "implement payment gateway"
# Output: Suggested: feature/payment-gateway-integration

git checkout -b feature/payment-gateway-integration

# Make commits...
git add .
gitsmart commit

# Generate PR description
gitsmart pr --output pr.md

# Create PR using GitHub CLI
gh pr create --body-file pr.md
```

### 3. Code Review Before Push

```bash
# Review staged changes
gitsmart review

# Review shows:
# - Potential bugs
# - Style issues
# - Security concerns
# - Performance suggestions

# After review, push with confidence
git push
```

## 🎯 Roadmap

### v0.1.0 (Current)
- ✅ Basic CLI structure
- ✅ Commit message generation
- ✅ PR description writer
- ✅ Branch naming suggestions
- ✅ Code review
- ✅ Git analytics

### v0.2.0 (Planned)
- [ ] Interactive commit mode
- [ ] Custom commit templates
- [ ] Multi-language support
- [ ] GitHub/GitLab integration
- [ ] Pre-commit hook support

### v0.3.0 (Planned)
- [ ] AI-powered merge conflict resolution
- [ ] Repository optimization suggestions
- [ ] Team collaboration features
- [ ] Web dashboard
- [ ] CI/CD integrations

## 🤝 Contributing

Contributions welcome! Please read our [Contributing Guide](CONTRIBUTING.md).

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`gitsmart commit` 😉)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- OpenAI and Anthropic for their amazing APIs
- The Click team for the excellent CLI framework
- Git community for the powerful version control system

## 📞 Support

- 🐛 [Report Issues](https://github.com/Everaldtah/AI-git-assistant.v0.1/issues)
- 💡 [Request Features](https://github.com/Everaldtah/AI-git-assistant.v0.1/discussions)
- 📧 Email: support@everaldlabs.com

---

Built with ❤️ by [Everald Labs](https://github.com/Everaldtah)

**Star ⭐ this repo if you find it helpful!**
