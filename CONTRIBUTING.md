# Contributing to zen-installer

Thank you for considering contributing to zen-installer! This document provides guidelines and instructions for contributing to the project.

## 🎯 How Can You Contribute?

There are many ways to contribute to zen-installer:

- 🐛 **Report bugs** - Found a problem? Let us know!
- ✨ **Suggest features** - Have an idea? Share it with us!
- 📝 **Improve documentation** - Help make docs clearer
- 🔧 **Add new tools** - Expand our security toolkit
- 💻 **Fix issues** - Submit bug fixes and improvements
- 🧪 **Write tests** - Help improve code quality

## 📋 Getting Started

### Prerequisites

- Python 3.10 or higher
- WSL2 with Ubuntu/Debian
- Git for version control
- Basic knowledge of Python and bash scripting

### Development Setup

```bash
# Fork and clone the repository
git clone https://github.com/YOUR_USERNAME/zen-installer.git
cd zen-installer

# Install dependencies
python3 -m pip install -r requirements.txt --user

# Verify installation
python3 zen_installer.py --check-environment
python3 zen_installer.py --list-tools
```

## 🐛 Reporting Bugs

Before reporting a bug, please:

1. Check [existing issues](https://github.com/yourusername/zen-installer/issues) to avoid duplicates
2. Update to the latest version and see if the issue persists
3. Gather relevant information

### Bug Report Template

```markdown
**Describe the bug**
A clear description of what the bug is.

**To Reproduce**
Steps to reproduce the behavior:
1. Run command '...'
2. See error

**Expected behavior**
What you expected to happen.

**Environment:**
- OS: [e.g., WSL2 Ubuntu 24.04]
- Python Version: [e.g., 3.12.3]
- zen-installer Version: [e.g., 2.0.0]

**Additional context**
- Include verbose output: `python3 zen_installer.py --verbose ...`
- Attach log file from ~/.zen-installer/logs/
- Screenshots if applicable
```

## ✨ Suggesting Features

We love new ideas! To suggest a feature:

1. Check if it's already been suggested
2. Create a new issue with the "enhancement" label
3. Provide detailed description and use cases

### Feature Request Template

```markdown
**Feature Description**
Clear description of the proposed feature.

**Use Case**
Why is this feature needed? Who would benefit?

**Proposed Implementation**
If you have ideas on how to implement this.

**Alternatives Considered**
Other approaches you've thought about.
```

## 🔧 Adding New Tools

Want to add a new security tool? Great! Here's how:

### 1. Update `tools.py`

Add your tool to the `SECURITY_TOOLS` dictionary:

```python
'toolname': ToolMetadata(
    name='toolname',
    package='apt-package-name',
    description='Brief description of what the tool does',
    category='Tool Category',  # e.g., 'Web Security', 'Network Scanning'
    check_command='command-to-verify-installation',  # optional, defaults to name
    requires_root=False,  # Set to True if tool requires sudo
    homepage='https://tool-website.com/',  # optional
    post_install_notes='Usage: toolname [options]',  # optional
    alternatives=['alternative-tool1', 'alternative-tool2']  # optional
),
```

### 2. Update Categories (if needed)

If you're adding a new category, update `TOOL_CATEGORIES`:

```python
TOOL_CATEGORIES = {
    # ... existing categories ...
    'Your New Category': ['toolname', 'anothertool'],
}
```

### 3. Test Your Addition

```bash
# Verify tool appears in list
python3 zen_installer.py --list-tools

# Test dry run
python3 zen_installer.py --dry-run --install toolname

# Test actual installation
python3 zen_installer.py --install toolname

# Verify installation
python3 zen_installer.py --list-tools | grep toolname
```

### 4. Update Documentation

Add the tool to README.md in the appropriate category section.

## 💻 Code Contributions

### Branch Strategy

- `main` - Stable release branch
- `develop` - Development branch
- `feature/your-feature` - Feature branches
- `bugfix/issue-number` - Bug fix branches

### Workflow

1. **Fork the repository**
2. **Create a feature branch**
   ```bash
   git checkout -b feature/amazing-feature
   ```
3. **Make your changes**
4. **Test thoroughly**
   ```bash
   python3 zen_installer.py --check-environment
   python3 zen_installer.py --dry-run --install-all
   ```
5. **Commit with clear messages**
   ```bash
   git commit -m "Add: New tool XYZ with complete metadata"
   ```
6. **Push to your fork**
   ```bash
   git push origin feature/amazing-feature
   ```
7. **Create a Pull Request**

### Commit Message Guidelines

Use clear, descriptive commit messages:

- `Add:` for new features
- `Fix:` for bug fixes
- `Update:` for updates to existing features
- `Docs:` for documentation changes
- `Refactor:` for code refactoring
- `Test:` for adding tests

Examples:
```
Add: Support for metasploit framework
Fix: Installation retry logic not working
Update: Improve error handling in installer.py
Docs: Add examples for dry-run mode
Refactor: Simplify environment checking logic
```

## 📝 Code Style

### Python Style Guidelines

- Follow [PEP 8](https://www.python.org/dev/peps/pep-0008/)
- Use **4 spaces** for indentation (no tabs)
- **Line length**: Max 100 characters
- Use **type hints** where appropriate
- Write **docstrings** for all functions and classes

### Example

```python
def install_tool(
    tool_name: str,
    retry_count: int = 2
) -> InstallResult:
    """
    Install a single security tool with retry logic.
    
    Args:
        tool_name: Name of the tool to install
        retry_count: Number of retries on failure (default: 2)
    
    Returns:
        InstallResult object containing status and details
    
    Raises:
        ToolNotFoundException: If tool not found in catalog
    """
    # Implementation here
    pass
```

### Bash Style Guidelines

- Use **4 spaces** for indentation
- Add **comments** for complex sections
- Use **descriptive function names**
- Check return codes
- Quote variables: `"$variable"`

## 🧪 Testing

### Manual Testing Checklist

Before submitting a PR, test:

- [ ] `--check-environment` works correctly
- [ ] `--list-tools` displays all tools
- [ ] `--list-detailed` shows detailed info
- [ ] `--install <tool>` installs successfully
- [ ] `--install-all` works without errors
- [ ] `--update-tools` updates correctly
- [ ] `--dry-run` mode doesn't make changes
- [ ] `--verbose` mode provides detailed output
- [ ] `--interactive` mode functions properly
- [ ] Error handling works for invalid inputs
- [ ] Logs are created correctly

### Testing Commands

```bash
# Environment check
python3 zen_installer.py --check-environment

# List tools
python3 zen_installer.py --list-tools
python3 zen_installer.py --list-detailed

# Dry run tests
python3 zen_installer.py --dry-run --install nmap
python3 zen_installer.py --dry-run --install-all
python3 zen_installer.py --dry-run --update-tools

# Installation tests
python3 zen_installer.py --install nmap
python3 zen_installer.py --update-tools nmap

# Interactive mode
python3 zen_installer.py --interactive

# Error cases
python3 zen_installer.py --install nonexistent-tool
python3 zen_installer.py --update-tools invalid-tool
```

## 📦 Pull Request Process

### Before Submitting

1. **Update documentation** if you've added features
2. **Test thoroughly** on WSL2 Ubuntu
3. **Follow code style** guidelines
4. **Write clear commit** messages
5. **Update CHANGELOG.md** (if applicable)

### PR Template

```markdown
## Description
Brief description of changes.

## Type of Change
- [ ] Bug fix
- [ ] New feature
- [ ] Documentation update
- [ ] Refactoring

## Testing Done
- [ ] Tested on WSL2 Ubuntu 24.04
- [ ] Tested all affected commands
- [ ] Verified no regressions

## Checklist
- [ ] Code follows style guidelines
- [ ] Documentation updated
- [ ] Tested in dry-run mode
- [ ] No breaking changes

## Related Issues
Closes #issue_number
```

### Review Process

1. Maintainers will review your PR
2. Address any requested changes
3. Once approved, your PR will be merged
4. Your contribution will be credited

## 🎨 Documentation

### Updating Documentation

When adding features or making changes:

1. Update **README.md** with new features/tools
2. Update **inline help** in `zen_installer.py`
3. Add **docstrings** to new functions
4. Update **CHANGELOG.md** with version changes

### Documentation Style

- Use **clear, simple language**
- Provide **examples** for commands
- Include **screenshots** where helpful
- Keep formatting **consistent**

## 🏆 Recognition

Contributors will be:

- Listed in **CONTRIBUTORS.md**
- Mentioned in **release notes**
- Credited in **commit history**

## ❓ Questions?

Have questions? Feel free to:

- Open a **discussion** on GitHub
- Create an **issue** with the "question" label
- Check existing **documentation** and **issues**

## 📜 Code of Conduct

### Our Standards

- **Be respectful** and inclusive
- **Be constructive** in criticism
- **Focus on what's best** for the community
- **Show empathy** towards others

### Unacceptable Behavior

- Harassment or discriminatory language
- Trolling or insulting comments
- Personal or political attacks
- Publishing others' private information

### Enforcement

Violations may result in:
- Warning
- Temporary ban
- Permanent ban

## 📄 License

By contributing, you agree that your contributions will be licensed under the MIT License.

---

**Thank you for contributing to zen-installer!** 🎉

Your contributions help make security testing more accessible to everyone.
