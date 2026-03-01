# Contributing to GitSmart

First off, thank you for considering contributing to GitSmart! It's people like you that make GitSmart such a great tool.

## Development Setup

1. Fork and clone the repository:
```bash
git clone https://github.com/YOUR_USERNAME/AI-git-assistant.v0.1.git
cd AI-git-assistant.v0.1
```

2. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install development dependencies:
```bash
pip install -e ".[dev]"
```

4. Set up your API key:
```bash
export OPENAI_API_KEY="your-key-here"
# or
export ANTHROPIC_API_KEY="your-key-here"
```

## Running Tests

```bash
pytest
```

## Code Style

We follow PEP 8 guidelines. Please ensure your code passes:
```bash
flake8 gitsmart
black --check gitsmart
```

## Pull Request Process

1. Create a feature branch (`git checkout -b feature/amazing-feature`)
2. Make your changes
3. Add tests for new functionality
4. Ensure all tests pass
5. Commit your changes (`gitsmart commit` 😉)
6. Push to your branch
7. Open a Pull Request

## Commit Messages

We follow conventional commits:
- `feat:` for new features
- `fix:` for bug fixes
- `docs:` for documentation
- `test:` for tests
- `refactor:` for code refactoring

## Reporting Bugs

Please use the GitHub issue tracker and include:
- A clear description of the bug
- Steps to reproduce
- Expected vs actual behavior
- Your environment (OS, Python version, etc.)

## Feature Requests

We welcome feature requests! Please open an issue with:
- A clear description of the feature
- Why it would be useful
- Possible implementation approach

## License

By contributing, you agree that your contributions will be licensed under the MIT License.

## Questions?

Feel free to open an issue or reach out to the maintainers.

Thank you for contributing! 🎉
