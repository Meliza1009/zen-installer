#!/usr/bin/env python3
"""
utils.py - Utility functions for environment checks, logging, and helpers
"""

import os
import sys
import subprocess
import logging
from pathlib import Path
from datetime import datetime
from typing import Tuple, Optional, List
from packaging import version


# Setup logging directory and file
LOG_DIR = Path.home() / '.zen-installer' / 'logs'
LOG_DIR.mkdir(parents=True, exist_ok=True)
LOG_FILE = LOG_DIR / f"zen-installer_{datetime.now().strftime('%Y%m%d_%H%M%S')}.log"


def setup_logging(verbose: bool = False) -> logging.Logger:
    """
    Setup logging configuration
    
    Args:
        verbose: Enable verbose logging
    
    Returns:
        Configured logger instance
    """
    log_level = logging.DEBUG if verbose else logging.INFO
    
    # Create logger
    logger = logging.getLogger('zen-installer')
    logger.setLevel(log_level)
    
    # File handler
    file_handler = logging.FileHandler(LOG_FILE)
    file_handler.setLevel(logging.DEBUG)
    file_formatter = logging.Formatter(
        '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    )
    file_handler.setFormatter(file_formatter)
    
    # Console handler
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setLevel(log_level)
    console_formatter = logging.Formatter('%(message)s')
    console_handler.setFormatter(console_formatter)
    
    # Add handlers
    logger.addHandler(file_handler)
    logger.addHandler(console_handler)
    
    return logger


def run_command(
    command: List[str],
    capture_output: bool = True,
    timeout: int = 300,
    logger: Optional[logging.Logger] = None
) -> Tuple[bool, str, str]:
    """
    Execute a shell command with error handling
    
    Args:
        command: List of command arguments
        capture_output: Whether to capture stdout/stderr
        timeout: Command timeout in seconds
        logger: Logger instance for logging
    
    Returns:
        Tuple of (success: bool, stdout: str, stderr: str)
    """
    if logger:
        logger.debug(f"Executing command: {' '.join(command)}")
    
    try:
        if capture_output:
            result = subprocess.run(
                command,
                capture_output=True,
                text=True,
                timeout=timeout
            )
            success = result.returncode == 0
            stdout = result.stdout.strip()
            stderr = result.stderr.strip()
            
            if logger:
                if success:
                    logger.debug(f"Command succeeded: {stdout[:200]}")
                else:
                    logger.error(f"Command failed: {stderr[:200]}")
            
            return success, stdout, stderr
        else:
            result = subprocess.run(command, timeout=timeout)
            return result.returncode == 0, "", ""
    except subprocess.TimeoutExpired:
        error_msg = f"Command timed out after {timeout} seconds"
        if logger:
            logger.error(error_msg)
        return False, "", error_msg
    except Exception as e:
        error_msg = str(e)
        if logger:
            logger.error(f"Command execution failed: {error_msg}")
        return False, "", error_msg


def check_wsl2() -> Tuple[bool, str]:
    """
    Check if running inside WSL2
    
    Returns:
        Tuple of (is_wsl2: bool, version_info: str)
    """
    try:
        if os.path.exists('/proc/version'):
            with open('/proc/version', 'r') as f:
                version_info = f.read().lower()
                if 'microsoft' in version_info or 'wsl' in version_info:
                    if 'wsl2' in version_info or 'microsoft-standard' in version_info:
                        return True, "WSL2 detected"
                    # Check kernel version for WSL2
                    success, output, _ = run_command(['uname', '-r'])
                    if success and 'microsoft' in output.lower():
                        return True, f"WSL2 (kernel: {output})"
        return False, "Not running in WSL2"
    except Exception as e:
        return False, f"Error detecting WSL2: {e}"


def check_ubuntu_version() -> Tuple[bool, str]:
    """
    Check Ubuntu distribution and version
    
    Returns:
        Tuple of (is_ubuntu: bool, version_info: str)
    """
    try:
        if os.path.exists('/etc/os-release'):
            with open('/etc/os-release', 'r') as f:
                content = f.read()
                lines = dict(line.split('=', 1) for line in content.strip().split('\n') if '=' in line)
                
                name = lines.get('NAME', '').strip('"').lower()
                version_info = lines.get('VERSION', '').strip('"')
                version_id = lines.get('VERSION_ID', '').strip('"')
                
                if 'ubuntu' in name or 'debian' in name:
                    return True, f"{lines.get('NAME', 'Unknown').strip('\"')} {version_id}"
                return False, f"Unsupported distribution: {name}"
        return False, "Cannot detect distribution"
    except Exception as e:
        return False, f"Error detecting distribution: {e}"


def check_python_version() -> Tuple[bool, str]:
    """
    Check Python version (requires 3.10+)
    
    Returns:
        Tuple of (is_compatible: bool, version_info: str)
    """
    python_version = sys.version_info
    version_str = f"{python_version.major}.{python_version.minor}.{python_version.micro}"
    
    if python_version.major == 3 and python_version.minor >= 10:
        return True, f"Python {version_str}"
    else:
        return False, f"Python {version_str} (requires 3.10+)"


def check_sudo_available() -> Tuple[bool, str]:
    """
    Check if sudo is available and user has privileges
    
    Returns:
        Tuple of (has_sudo: bool, message: str)
    """
    # Check if sudo exists
    success, _, _ = run_command(['which', 'sudo'])
    if not success:
        return False, "sudo is not installed"
    
    # Check if user can run sudo without password prompt
    success, _, _ = run_command(['sudo', '-n', 'true'])
    if success:
        return True, "sudo available (passwordless)"
    else:
        return True, "sudo available (may require password)"


def check_pip_installed() -> Tuple[bool, str]:
    """
    Check if pip3 is installed
    
    Returns:
        Tuple of (is_installed: bool, version_info: str)
    """
    success, output, _ = run_command(['pip3', '--version'])
    if success:
        return True, output
    return False, "pip3 not installed"


def is_tool_installed(tool_name: str, check_command: Optional[str] = None) -> bool:
    """
    Check if a tool is installed
    
    Args:
        tool_name: Name of the tool
        check_command: Command to check (if different from tool_name)
    
    Returns:
        True if installed, False otherwise
    """
    command = check_command or tool_name
    
    # Handle special cases
    if tool_name == 'dnsutils':
        command = 'dig'
    
    success, _, _ = run_command(['which', command])
    return success


def get_tool_version(tool_name: str) -> Optional[str]:
    """
    Get installed version of a tool
    
    Args:
        tool_name: Name of the tool
    
    Returns:
        Version string or None if not available
    """
    try:
        # Try common version flags
        for flag in ['--version', '-v', '-V', 'version']:
            success, output, _ = run_command([tool_name, flag], timeout=5)
            if success and output:
                # Extract version number
                lines = output.split('\n')[0]
                return lines.strip()
        return None
    except:
        return None


def compare_versions(version1: str, version2: str) -> int:
    """
    Compare two version strings
    
    Args:
        version1: First version string
        version2: Second version string
    
    Returns:
        -1 if version1 < version2, 0 if equal, 1 if version1 > version2
    """
    try:
        v1 = version.parse(version1)
        v2 = version.parse(version2)
        
        if v1 < v2:
            return -1
        elif v1 > v2:
            return 1
        else:
            return 0
    except:
        return 0


def format_size(bytes_size: int) -> str:
    """
    Format byte size to human-readable format
    
    Args:
        bytes_size: Size in bytes
    
    Returns:
        Formatted size string
    """
    for unit in ['B', 'KB', 'MB', 'GB', 'TB']:
        if bytes_size < 1024.0:
            return f"{bytes_size:.1f} {unit}"
        bytes_size /= 1024.0
    return f"{bytes_size:.1f} PB"


def get_disk_space() -> Tuple[int, int, int]:
    """
    Get disk space information
    
    Returns:
        Tuple of (total, used, free) in bytes
    """
    try:
        stat = os.statvfs('/')
        total = stat.f_blocks * stat.f_frsize
        free = stat.f_bavail * stat.f_frsize
        used = total - free
        return total, used, free
    except:
        return 0, 0, 0


def confirm_action(message: str, default: bool = False) -> bool:
    """
    Ask user for confirmation
    
    Args:
        message: Confirmation message
        default: Default value if user just presses Enter
    
    Returns:
        True if user confirmed, False otherwise
    """
    suffix = " [Y/n]: " if default else " [y/N]: "
    
    while True:
        try:
            response = input(message + suffix).strip().lower()
            
            if not response:
                return default
            
            if response in ['y', 'yes']:
                return True
            elif response in ['n', 'no']:
                return False
            else:
                print("Please enter 'y' or 'n'")
        except KeyboardInterrupt:
            print("\nCancelled by user")
            return False


def create_backup(filepath: Path) -> bool:
    """
    Create a backup of a file
    
    Args:
        filepath: Path to file to backup
    
    Returns:
        True if backup created successfully
    """
    try:
        if filepath.exists():
            backup_path = filepath.with_suffix(filepath.suffix + '.backup')
            import shutil
            shutil.copy2(filepath, backup_path)
            return True
        return False
    except Exception:
        return False
