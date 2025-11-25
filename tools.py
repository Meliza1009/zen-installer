#!/usr/bin/env python3
"""
tools.py - Metadata and configuration for all security tools
Contains tool definitions, descriptions, requirements, and installation details
"""

from typing import Dict, List, Optional
from dataclasses import dataclass


@dataclass
class ToolMetadata:
    """Metadata for a security tool"""
    name: str
    package: str
    description: str
    category: str
    check_command: Optional[str] = None  # Command to check if installed
    requires_root: bool = False
    post_install_notes: Optional[str] = None
    homepage: Optional[str] = None
    alternatives: Optional[List[str]] = None


# Define all available security tools
SECURITY_TOOLS: Dict[str, ToolMetadata] = {
    'nmap': ToolMetadata(
        name='nmap',
        package='nmap',
        description='Network exploration tool and security/port scanner',
        category='Network Scanning',
        check_command='nmap',
        homepage='https://nmap.org/',
        post_install_notes='Basic usage: nmap -sV <target>'
    ),
    
    'wireshark-cli': ToolMetadata(
        name='wireshark-cli',
        package='tshark',
        description='Network protocol analyzer (CLI version)',
        category='Network Analysis',
        check_command='tshark',
        requires_root=True,
        homepage='https://www.wireshark.org/',
        post_install_notes='May require root/sudo for packet capture. Use: tshark -i <interface>',
        alternatives=['tcpdump']
    ),
    
    'sqlmap': ToolMetadata(
        name='sqlmap',
        package='sqlmap',
        description='Automatic SQL injection and database takeover tool',
        category='Web Security',
        check_command='sqlmap',
        homepage='https://sqlmap.org/',
        post_install_notes='Usage: sqlmap -u "http://target.com/page?id=1"'
    ),
    
    'nikto': ToolMetadata(
        name='nikto',
        package='nikto',
        description='Web server vulnerability scanner',
        category='Web Security',
        check_command='nikto',
        homepage='https://cirt.net/Nikto2',
        post_install_notes='Usage: nikto -h http://target.com'
    ),
    
    'hashcat': ToolMetadata(
        name='hashcat',
        package='hashcat',
        description='Advanced password recovery and cracking tool',
        category='Password Cracking',
        check_command='hashcat',
        homepage='https://hashcat.net/hashcat/',
        post_install_notes='Supports GPU acceleration. Usage: hashcat -m <hash-type> <hash-file> <wordlist>'
    ),
    
    'hydra': ToolMetadata(
        name='hydra',
        package='hydra',
        description='Network login cracker supporting many protocols',
        category='Password Cracking',
        check_command='hydra',
        homepage='https://github.com/vanhauser-thc/thc-hydra',
        post_install_notes='Usage: hydra -l <user> -P <wordlist> <target> <protocol>'
    ),
    
    'john': ToolMetadata(
        name='john',
        package='john',
        description='John the Ripper - password cracking tool',
        category='Password Cracking',
        check_command='john',
        homepage='https://www.openwall.com/john/',
        post_install_notes='Usage: john --wordlist=<wordlist> <hash-file>'
    ),
    
    'gobuster': ToolMetadata(
        name='gobuster',
        package='gobuster',
        description='Directory/file & DNS busting tool written in Go',
        category='Web Security',
        check_command='gobuster',
        homepage='https://github.com/OJ/gobuster',
        post_install_notes='Usage: gobuster dir -u http://target.com -w <wordlist>'
    ),
    
    'dirb': ToolMetadata(
        name='dirb',
        package='dirb',
        description='Web content scanner for finding existing/hidden directories',
        category='Web Security',
        check_command='dirb',
        homepage='http://dirb.sourceforge.net/',
        post_install_notes='Usage: dirb http://target.com <wordlist>',
        alternatives=['gobuster', 'dirbuster']
    ),
    
    'whois': ToolMetadata(
        name='whois',
        package='whois',
        description='Domain information lookup and WHOIS client',
        category='Information Gathering',
        check_command='whois',
        post_install_notes='Usage: whois domain.com'
    ),
    
    'dnsutils': ToolMetadata(
        name='dnsutils',
        package='dnsutils',
        description='DNS utilities including dig, nslookup, and nsupdate',
        category='Information Gathering',
        check_command='dig',
        post_install_notes='Usage: dig domain.com, nslookup domain.com'
    ),
    
    'netcat': ToolMetadata(
        name='netcat',
        package='netcat-traditional',
        description='TCP/IP Swiss Army knife for network connections',
        category='Network Tools',
        check_command='nc.traditional',
        homepage='http://netcat.sourceforge.net/',
        post_install_notes='Usage: nc -l -p <port> (listen), nc <host> <port> (connect)'
    ),
    
    'tcpdump': ToolMetadata(
        name='tcpdump',
        package='tcpdump',
        description='Command-line packet analyzer for network traffic capture',
        category='Network Analysis',
        check_command='tcpdump',
        requires_root=True,
        homepage='https://www.tcpdump.org/',
        post_install_notes='Requires root. Usage: sudo tcpdump -i <interface>'
    ),
    
    'aircrack-ng': ToolMetadata(
        name='aircrack-ng',
        package='aircrack-ng',
        description='WiFi network security assessment suite',
        category='Wireless Security',
        check_command='aircrack-ng',
        requires_root=True,
        homepage='https://www.aircrack-ng.org/',
        post_install_notes='Requires wireless adapter with monitor mode support'
    ),
}


# Tool categories for organized display
TOOL_CATEGORIES = {
    'Network Scanning': ['nmap'],
    'Network Analysis': ['wireshark-cli', 'tcpdump'],
    'Network Tools': ['netcat'],
    'Web Security': ['sqlmap', 'nikto', 'gobuster', 'dirb'],
    'Password Cracking': ['hashcat', 'hydra', 'john'],
    'Information Gathering': ['whois', 'dnsutils'],
    'Wireless Security': ['aircrack-ng'],
}


def get_tool_by_name(name: str) -> Optional[ToolMetadata]:
    """Get tool metadata by name"""
    return SECURITY_TOOLS.get(name.lower())


def get_all_tool_names() -> List[str]:
    """Get list of all tool names"""
    return list(SECURITY_TOOLS.keys())


def get_tools_by_category(category: str) -> List[str]:
    """Get list of tool names in a specific category"""
    return TOOL_CATEGORIES.get(category, [])


def get_all_categories() -> List[str]:
    """Get list of all categories"""
    return list(TOOL_CATEGORIES.keys())


def get_tools_requiring_root() -> List[str]:
    """Get list of tools that require root privileges"""
    return [name for name, tool in SECURITY_TOOLS.items() if tool.requires_root]
