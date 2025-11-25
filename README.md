# 🛡️ zen-installer v2.0

> **Professional Security Tools Installer for WSL2 Ubuntu**

[![Version](https://img.shields.io/badge/version-2.0.0-blue.svg)](https://github.com/yourusername/zen-installer)
[![Python](https://img.shields.io/badge/python-3.10+-green.svg)](https://www.python.org/)
[![License](https://img.shields.io/badge/license-MIT-orange.svg)](LICENSE)
[![Platform](https://img.shields.io/badge/platform-WSL2-blueviolet.svg)](https://docs.microsoft.com/en-us/windows/wsl/)

A feature-rich, modular command-line tool that automates the installation and management of popular open-source security tools from Kali Linux, optimized for Windows WSL2 environments.

---

## ✨ Key Features

- **🎯 Interactive Mode** - User-friendly menu for tool selection
- **📦 Smart Installation** - Automatic detection and skipping of installed tools
- **🔄 Update Management** - Keep all tools up-to-date with one command
- **🎨 Rich TUI** - Beautiful terminal interface with progress bars and tables
- **📊 Environment Verification** - Comprehensive system requirements checking
- **🔍 Dry Run Mode** - Preview actions without making changes
- **📝 Detailed Logging** - Timestamped logs for troubleshooting
- **⚡ Retry Logic** - Automatic retry on installation failures
- **🔐 Permission Aware** - Warns about tools requiring special privileges
- **🎨 Modular Architecture** - Clean, maintainable codebase

---

## 🔧 Supported Tools (14)

### Network Scanning
- **nmap** - Network exploration and security/port scanner

### Network Analysis
- **wireshark-cli (tshark)** - Network protocol analyzer (CLI)
- **tcpdump** - Packet analyzer for network traffic capture

### Network Tools
- **netcat** - TCP/IP Swiss Army knife

### Web Security
- **sqlmap** - Automatic SQL injection tool
- **nikto** - Web server vulnerability scanner
- **gobuster** - Directory/file & DNS busting tool
- **dirb** - Web content scanner

### Password Cracking
- **hashcat** - Advanced password recovery
- **hydra** - Network login cracker
- **john** - John the Ripper password cracker

### Information Gathering
- **whois** - Domain information lookup
- **dnsutils** - DNS tools (dig, nslookup)

### Wireless Security
- **aircrack-ng** - WiFi security assessment suite

---

## 📋 Prerequisites

- **Windows 10/11** with WSL2 enabled
- **Ubuntu** (20.04 or later recommended) or Debian in WSL2
- **Python 3.10+**
- **sudo** privileges
- **2GB+** free disk space

---

## 🚀 Quick Start

### 1. Installation

```bash
# Clone or download to your WSL2 environment
cd ~
git clone https://github.com/yourusername/zen-installer.git
cd zen-installer

# Run the automated setup script
bash setup.sh
```

The setup script will:
- ✅ Verify system requirements
- ✅ Update APT package manager
- ✅ Install Python pip and dependencies
- ✅ Configure zen-installer

### 2. Verify Installation

```bash
python3 zen_installer.py --check-environment
```

### 3. Start Using

```bash
# Interactive mode (recommended for first-time users)
python3 zen_installer.py --interactive

# Or use direct commands
python3 zen_installer.py --list-tools
python3 zen_installer.py --install-all
```

---

## 📖 Usage

### Command Reference

```bash
# Interactive Mode (Menu-driven)
python3 zen_installer.py --interactive

# List all available tools
python3 zen_installer.py --list-tools

# List tools with detailed information
python3 zen_installer.py --list-detailed

# Check system environment
python3 zen_installer.py --check-environment

# Install all tools
python3 zen_installer.py --install-all

# Install specific tools
python3 zen_installer.py --install nmap sqlmap hydra

# Update all installed tools
python3 zen_installer.py --update-tools

# Update specific tools
python3 zen_installer.py --update-tools nmap hydra

# Dry run (preview without changes)
python3 zen_installer.py --dry-run --install-all

# Verbose mode (detailed logging)
python3 zen_installer.py --verbose --install nmap

# Show version
python3 zen_installer.py --version

# Show help
python3 zen_installer.py --help
```

### Example Workflows

#### First Time Setup
```bash
# 1. Run setup
bash setup.sh

# 2. Check environment
python3 zen_installer.py --check-environment

# 3. Use interactive mode
python3 zen_installer.py --interactive
```

#### Install Specific Category
```bash
# Interactive mode lets you select by category
python3 zen_installer.py --interactive

# Or install manually
python3 zen_installer.py --install sqlmap nikto gobuster dirb  # Web tools
python3 zen_installer.py --install hashcat hydra john  # Password tools
```

#### Keep Tools Updated
```bash
# Update all installed tools
python3 zen_installer.py --update-tools

# Update specific tools
python3 zen_installer.py --update-tools nmap wireshark-cli
```

#### Preview Before Installing
```bash
# See what would be installed without actually installing
python3 zen_installer.py --dry-run --install-all
python3 zen_installer.py --dry-run --install nmap sqlmap
```

---

## 🏗️ Project Structure

```
zen-installer/
├── zen_installer.py      # Main CLI entry point with rich TUI
├── tools.py              # Tool metadata and definitions
├── installer.py          # Installation logic and management
├── utils.py              # Utility functions and helpers
├── setup.sh              # Automated setup script
├── requirements.txt      # Python dependencies
├── README.md             # This file
├── LICENSE               # MIT License
└── .gitignore           # Git ignore rules
```

### Architecture

The project follows a modular design:

- **zen_installer.py** - CLI interface with argparse and rich formatting
- **tools.py** - Centralized tool metadata (descriptions, categories, requirements)
- **installer.py** - Core installation logic with retry and error handling
- **utils.py** - Environment checks, logging, and helper functions

---

## 🎨 Screenshots

### Interactive Mode
```
╔══════════════════════════════════════════════════════════╗
║                    ZEN INSTALLER v2.0                    ║
║          Kali Linux Tools for WSL2 Ubuntu                ║
║         Professional Security Toolkit Manager            ║
╚══════════════════════════════════════════════════════════╝

🎯 Interactive Mode

Select a category or choose 'All Tools':

  1. All Tools
  2. Network Scanning
  3. Network Analysis
  4. Web Security
  5. Password Cracking
  6. Information Gathering
  7. Wireless Security
```

### Installation Progress
```
📦 Installing 3 tool(s)...

⣾ Installing tools... ━━━━━━━━━━━━━━━━━━━━━━━━ 66% 2/3
```

### Environment Check
```
🔍 Checking Environment Requirements...

┌──────────────────────────────────────────────────────────┐
│ Check              │ Status        │ Details              │
├────────────────────┼───────────────┼──────────────────────┤
│ WSL2 Detection     │ ✓ PASS        │ WSL2 detected        │
│ Distribution       │ ✓ PASS        │ Ubuntu 24.04         │
│ Python Version     │ ✓ PASS        │ Python 3.12.3        │
│ sudo Privileges    │ ✓ PASS        │ sudo available       │
│ Disk Space         │ ✓ PASS        │ Free: 45GB / 250GB   │
└──────────────────────────────────────────────────────────┘

✓ All critical checks passed!
```

---

## 🛠️ Advanced Features

### Dry Run Mode

Test installations without making any changes:

```bash
python3 zen_installer.py --dry-run --install-all
python3 zen_installer.py --dry-run --update-tools
```

### Verbose Logging

Enable detailed logging for troubleshooting:

```bash
python3 zen_installer.py --verbose --install nmap
```

Logs are automatically saved to `~/.zen-installer/logs/`

### Environment Verification

Comprehensive system checks:

```bash
python3 zen_installer.py --check-environment
```

Verifies:
- WSL2 environment
- Ubuntu/Debian distribution
- Python 3.10+ compatibility
- sudo availability
- pip3 installation
- Available disk space

---

## 🐛 Troubleshooting

### "sudo requires password"

```bash
# Refresh sudo credentials before running
sudo -v
python3 zen_installer.py --install-all
```

### "Python module 'rich' not found"

```bash
# Reinstall dependencies
python3 -m pip install -r requirements.txt --user
```

### "Not detected as WSL2"

The tool will work on most Linux systems. This is just a warning. To suppress:

```bash
python3 zen_installer.py --install nmap  # Works on any Ubuntu/Debian
```

### "Failed to update APT cache"

```bash
# Manual APT update
sudo apt update
sudo apt upgrade

# Then retry installation
python3 zen_installer.py --install-all
```

### Installation Timeout

For slow connections, tools have a 5-minute timeout. If installations fail:

```bash
# Retry with verbose logging
python3 zen_installer.py --verbose --install <toolname>
```

### Permission Denied Errors

Some tools (wireshark, tcpdump, aircrack-ng) require special permissions:

```bash
# Run installation with sudo confirmation
python3 zen_installer.py --install wireshark-cli
```

---

## 🔒 Security & Legal Notice

### ⚠️ IMPORTANT: Ethical Use Only

These security tools are designed for **authorized security testing only**:

- ✅ **DO**: Use on systems you own or have written permission to test
- ✅ **DO**: Use for educational purposes in controlled environments
- ✅ **DO**: Use for authorized penetration testing and security assessments
- ❌ **DON'T**: Use on systems without explicit authorization
- ❌ **DON'T**: Use for illegal activities or unauthorized access

**Unauthorized access to computer systems is illegal in most jurisdictions.**

By using this tool, you acknowledge that:
- You understand and accept these terms
- You are solely responsible for your actions
- The authors assume no liability for misuse

---

## 🤝 Contributing

Contributions are welcome! Here's how you can help:

### Adding New Tools

1. Edit `tools.py` and add your tool to `SECURITY_TOOLS`:

```python
'newtool': ToolMetadata(
    name='newtool',
    package='package-name',
    description='Tool description',
    category='Category Name',
    check_command='command-to-check',
    homepage='https://tool-homepage.com/',
    post_install_notes='Usage tips'
)
```

2. Add the category if needed to `TOOL_CATEGORIES`
3. Test thoroughly
4. Submit a pull request

### Reporting Issues

- Use GitHub Issues for bug reports
- Include output with `--verbose` flag
- Mention your Ubuntu and Python versions

### Development Setup

```bash
# Clone repo
git clone https://github.com/yourusername/zen-installer.git
cd zen-installer

# Install dependencies
python3 -m pip install -r requirements.txt --user

# Run tests
python3 zen_installer.py --check-environment
python3 zen_installer.py --dry-run --install-all
```

---

## 📝 Changelog

### v2.0.0 (2025-11-25)

**Major Upgrade - Professional Release**

✨ New Features:
- Interactive mode with category selection
- Rich TUI with progress bars and formatted tables
- Update management system
- Dry run mode
- Verbose logging with timestamps
- Environment verification with detailed checks
- Modular architecture (tools.py, installer.py, utils.py)
- Retry logic for failed installations
- Tool categories and detailed descriptions

🔧 Improvements:
- Professional code structure
- Better error handling
- Comprehensive logging
- Enhanced documentation
- Improved setup script

### v1.0.0 (Initial Release)

- Basic installation functionality
- 14 security tools support
- Simple CLI interface
- WSL2 detection

---

## 📜 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

### MIT License Summary

- ✅ Commercial use
- ✅ Modification
- ✅ Distribution
- ✅ Private use
- ⚠️ Liability and warranty disclaimers apply

---

## 🙏 Acknowledgments

- **Kali Linux Team** - For curating these excellent security tools
- **Tool Developers** - For creating and maintaining these open-source projects
- **Microsoft WSL Team** - For making Linux on Windows possible
- **Rich Library** - For beautiful terminal formatting
- **Community Contributors** - For feedback and improvements

---

## 📞 Support & Contact

- **Documentation**: This README and inline help (`--help`)
- **Issues**: [GitHub Issues](https://github.com/yourusername/zen-installer/issues)
- **Logs**: Check `~/.zen-installer/logs/` for detailed logs

---

## 🌟 Star This Project

If you find zen-installer useful, please consider giving it a ⭐ on GitHub!

---

## 🗺️ Roadmap

Future enhancements planned:

- [ ] Support for additional Linux distributions
- [ ] Docker container support
- [ ] Backup/restore functionality
- [ ] Tool configuration management
- [ ] Dependency conflict resolution
- [ ] Plugin system for custom tools
- [ ] Web-based dashboard (optional)
- [ ] Scheduled updates
- [ ] Tool usage statistics
- [ ] Export/import tool lists

---

**Built with ❤️ for the security community**

*Remember: Use these tools responsibly and ethically. Always obtain proper authorization before testing systems.*

---

**Last Updated**: November 25, 2025  
**Version**: 2.0.0  
**Python**: 3.10+  
**Platform**: WSL2 Ubuntu/Debian
