# zen-installer v2.0 - Quick Reference

## 🚀 One-Line Setup
```bash
cd ~/zen-installer && bash setup.sh
```

## 📖 Essential Commands

### Installation
```bash
python3 zen_installer.py --install-all               # Install everything
python3 zen_installer.py --install nmap sqlmap       # Install specific tools
python3 zen_installer.py --interactive               # Interactive menu
```

### Information
```bash
python3 zen_installer.py --list-tools                # List all tools
python3 zen_installer.py --check-environment         # Verify system
```

### Updates
```bash
python3 zen_installer.py --update-tools              # Update all installed
python3 zen_installer.py --update-tools nmap hydra   # Update specific tools
```

### Advanced
```bash
python3 zen_installer.py --dry-run --install-all     # Preview without changes
python3 zen_installer.py --verbose --install nmap    # Detailed logging
python3 zen_installer.py --list-detailed             # Show categories
```

## 🔧 14 Security Tools

| Tool | Category | Purpose |
|------|----------|---------|
| nmap | Network Scanning | Port scanner |
| wireshark-cli | Network Analysis | Packet analyzer |
| sqlmap | Web Security | SQL injection |
| nikto | Web Security | Web scanner |
| hashcat | Password Cracking | Password recovery |
| hydra | Password Cracking | Login cracker |
| john | Password Cracking | John the Ripper |
| gobuster | Web Security | Directory buster |
| dirb | Web Security | Content scanner |
| whois | Information Gathering | Domain lookup |
| dnsutils | Information Gathering | DNS tools |
| netcat | Network Tools | Network Swiss Army knife |
| tcpdump | Network Analysis | Packet capture |
| aircrack-ng | Wireless Security | WiFi auditing |

## 📁 File Structure
```
zen-installer/
├── zen_installer.py    # Main CLI
├── tools.py            # Tool metadata
├── installer.py        # Install logic
├── utils.py            # Utilities
├── setup.sh            # Setup script
├── requirements.txt    # Dependencies
└── README.md           # Full docs
```

## 🐛 Quick Troubleshooting

**sudo requires password:**
```bash
sudo -v && python3 zen_installer.py --install-all
```

**Missing dependencies:**
```bash
python3 -m pip install -r requirements.txt --user
```

**Check logs:**
```bash
cat ~/.zen-installer/logs/*.log
```

## 🎯 Common Workflows

### First Time Setup
```bash
bash setup.sh
python3 zen_installer.py --check-environment
python3 zen_installer.py --interactive
```

### Install Web Testing Tools
```bash
python3 zen_installer.py --install sqlmap nikto gobuster dirb
```

### Install Password Cracking Tools
```bash
python3 zen_installer.py --install hashcat hydra john
```

### Keep Everything Updated
```bash
python3 zen_installer.py --update-tools
```

## 💡 Tips

- Use `--dry-run` to preview before installing
- Use `--verbose` for detailed output
- Check `--help` for all options
- Logs are in `~/.zen-installer/logs/`
- Interactive mode is best for first-time users

## 🔗 Quick Links

- Full Documentation: `README.md`
- Contributing Guide: `CONTRIBUTING.md`
- License: `LICENSE`
- Upgrade Details: `UPGRADE_SUMMARY.md`

## ⚠️ Remember

**Always use these tools ethically and legally!**
- Get authorization before testing
- Use only on systems you own
- Follow local laws and regulations

---

**Version**: 2.0.0 | **Python**: 3.10+ | **Platform**: WSL2 Ubuntu
