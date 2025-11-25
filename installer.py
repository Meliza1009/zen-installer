#!/usr/bin/env python3
"""
installer.py - Installation logic, dependency checks, and tool management
"""

import logging
from typing import Dict, List, Tuple, Optional
from dataclasses import dataclass
from enum import Enum

from tools import SECURITY_TOOLS, ToolMetadata, get_tool_by_name
from utils import run_command, is_tool_installed, get_tool_version


class InstallStatus(Enum):
    """Installation status enumeration"""
    SUCCESS = "success"
    FAILED = "failed"
    SKIPPED = "skipped"
    ALREADY_INSTALLED = "already_installed"


@dataclass
class InstallResult:
    """Result of an installation operation"""
    tool_name: str
    status: InstallStatus
    message: str
    version: Optional[str] = None


class ToolInstaller:
    """Handles installation and management of security tools"""
    
    def __init__(self, logger: Optional[logging.Logger] = None, dry_run: bool = False):
        """
        Initialize the installer
        
        Args:
            logger: Logger instance
            dry_run: If True, only simulate installations
        """
        self.logger = logger or logging.getLogger('zen-installer')
        self.dry_run = dry_run
        self.apt_cache_updated = False
    
    def update_apt_cache(self, force: bool = False) -> bool:
        """
        Update APT package cache
        
        Args:
            force: Force update even if already updated
        
        Returns:
            True if successful
        """
        if self.apt_cache_updated and not force:
            self.logger.debug("APT cache already updated, skipping")
            return True
        
        if self.dry_run:
            self.logger.info("[DRY RUN] Would update APT package cache")
            self.apt_cache_updated = True
            return True
        
        self.logger.info("Updating APT package cache...")
        success, stdout, stderr = run_command(
            ['sudo', 'apt', 'update'],
            capture_output=True,
            logger=self.logger
        )
        
        if success:
            self.logger.info("APT cache updated successfully")
            self.apt_cache_updated = True
            return True
        else:
            self.logger.error(f"Failed to update APT cache: {stderr}")
            return False
    
    def check_tool_installed(self, tool_name: str) -> Tuple[bool, Optional[str]]:
        """
        Check if a tool is installed and get its version
        
        Args:
            tool_name: Name of the tool
        
        Returns:
            Tuple of (is_installed, version)
        """
        tool = get_tool_by_name(tool_name)
        if not tool:
            return False, None
        
        installed = is_tool_installed(tool_name, tool.check_command)
        version = None
        
        if installed:
            version = get_tool_version(tool.check_command or tool_name)
        
        return installed, version
    
    def install_tool(self, tool_name: str, retry_count: int = 2) -> InstallResult:
        """
        Install a single tool
        
        Args:
            tool_name: Name of the tool to install
            retry_count: Number of retries on failure
        
        Returns:
            InstallResult object
        """
        tool = get_tool_by_name(tool_name)
        if not tool:
            return InstallResult(
                tool_name=tool_name,
                status=InstallStatus.FAILED,
                message=f"Unknown tool: {tool_name}"
            )
        
        # Check if already installed
        is_installed, current_version = self.check_tool_installed(tool_name)
        if is_installed:
            self.logger.info(f"✓ {tool_name} is already installed")
            return InstallResult(
                tool_name=tool_name,
                status=InstallStatus.ALREADY_INSTALLED,
                message="Already installed",
                version=current_version
            )
        
        # Dry run mode
        if self.dry_run:
            self.logger.info(f"[DRY RUN] Would install: {tool_name} (package: {tool.package})")
            return InstallResult(
                tool_name=tool_name,
                status=InstallStatus.SUCCESS,
                message="Would be installed (dry run)"
            )
        
        # Attempt installation with retries
        for attempt in range(retry_count + 1):
            if attempt > 0:
                self.logger.warning(f"Retry {attempt}/{retry_count} for {tool_name}")
            
            self.logger.info(f"Installing {tool_name}...")
            success, stdout, stderr = run_command(
                ['sudo', 'apt', 'install', '-y', tool.package],
                capture_output=True,
                logger=self.logger
            )
            
            if success:
                # Verify installation
                is_installed, version = self.check_tool_installed(tool_name)
                if is_installed:
                    self.logger.info(f"✓ {tool_name} installed successfully")
                    return InstallResult(
                        tool_name=tool_name,
                        status=InstallStatus.SUCCESS,
                        message="Installed successfully",
                        version=version
                    )
                else:
                    self.logger.warning(f"Installation reported success but {tool_name} not found")
            
            if attempt < retry_count:
                self.logger.warning(f"Installation failed, retrying...")
        
        # All retries failed
        self.logger.error(f"✗ Failed to install {tool_name}")
        return InstallResult(
            tool_name=tool_name,
            status=InstallStatus.FAILED,
            message=f"Installation failed after {retry_count + 1} attempts"
        )
    
    def install_multiple(self, tool_names: List[str]) -> Dict[str, InstallResult]:
        """
        Install multiple tools
        
        Args:
            tool_names: List of tool names to install
        
        Returns:
            Dictionary mapping tool names to InstallResult
        """
        results = {}
        
        # Update APT cache once before installing
        if not self.update_apt_cache():
            self.logger.error("Failed to update APT cache, aborting installation")
            return results
        
        for tool_name in tool_names:
            result = self.install_tool(tool_name)
            results[tool_name] = result
        
        return results
    
    def update_tool(self, tool_name: str) -> InstallResult:
        """
        Update a single tool to latest version
        
        Args:
            tool_name: Name of the tool to update
        
        Returns:
            InstallResult object
        """
        tool = get_tool_by_name(tool_name)
        if not tool:
            return InstallResult(
                tool_name=tool_name,
                status=InstallStatus.FAILED,
                message=f"Unknown tool: {tool_name}"
            )
        
        # Check if installed
        is_installed, current_version = self.check_tool_installed(tool_name)
        if not is_installed:
            self.logger.warning(f"{tool_name} is not installed, installing instead...")
            return self.install_tool(tool_name)
        
        # Dry run mode
        if self.dry_run:
            self.logger.info(f"[DRY RUN] Would update: {tool_name} (package: {tool.package})")
            return InstallResult(
                tool_name=tool_name,
                status=InstallStatus.SUCCESS,
                message="Would be updated (dry run)",
                version=current_version
            )
        
        # Update tool
        self.logger.info(f"Updating {tool_name}...")
        success, stdout, stderr = run_command(
            ['sudo', 'apt', 'install', '--only-upgrade', '-y', tool.package],
            capture_output=True,
            logger=self.logger
        )
        
        if success:
            new_version = get_tool_version(tool.check_command or tool_name)
            if new_version and new_version != current_version:
                self.logger.info(f"✓ {tool_name} updated from {current_version} to {new_version}")
                return InstallResult(
                    tool_name=tool_name,
                    status=InstallStatus.SUCCESS,
                    message=f"Updated from {current_version} to {new_version}",
                    version=new_version
                )
            else:
                self.logger.info(f"✓ {tool_name} is already at the latest version")
                return InstallResult(
                    tool_name=tool_name,
                    status=InstallStatus.SKIPPED,
                    message="Already at latest version",
                    version=current_version
                )
        else:
            self.logger.error(f"✗ Failed to update {tool_name}")
            return InstallResult(
                tool_name=tool_name,
                status=InstallStatus.FAILED,
                message="Update failed"
            )
    
    def update_multiple(self, tool_names: List[str]) -> Dict[str, InstallResult]:
        """
        Update multiple tools
        
        Args:
            tool_names: List of tool names to update
        
        Returns:
            Dictionary mapping tool names to InstallResult
        """
        results = {}
        
        # Update APT cache before updating tools
        if not self.update_apt_cache(force=True):
            self.logger.error("Failed to update APT cache, aborting updates")
            return results
        
        for tool_name in tool_names:
            result = self.update_tool(tool_name)
            results[tool_name] = result
        
        return results
    
    def uninstall_tool(self, tool_name: str) -> InstallResult:
        """
        Uninstall a tool
        
        Args:
            tool_name: Name of the tool to uninstall
        
        Returns:
            InstallResult object
        """
        tool = get_tool_by_name(tool_name)
        if not tool:
            return InstallResult(
                tool_name=tool_name,
                status=InstallStatus.FAILED,
                message=f"Unknown tool: {tool_name}"
            )
        
        # Check if installed
        is_installed, _ = self.check_tool_installed(tool_name)
        if not is_installed:
            self.logger.info(f"{tool_name} is not installed")
            return InstallResult(
                tool_name=tool_name,
                status=InstallStatus.SKIPPED,
                message="Not installed"
            )
        
        # Dry run mode
        if self.dry_run:
            self.logger.info(f"[DRY RUN] Would uninstall: {tool_name} (package: {tool.package})")
            return InstallResult(
                tool_name=tool_name,
                status=InstallStatus.SUCCESS,
                message="Would be uninstalled (dry run)"
            )
        
        # Uninstall tool
        self.logger.info(f"Uninstalling {tool_name}...")
        success, stdout, stderr = run_command(
            ['sudo', 'apt', 'remove', '-y', tool.package],
            capture_output=True,
            logger=self.logger
        )
        
        if success:
            self.logger.info(f"✓ {tool_name} uninstalled successfully")
            return InstallResult(
                tool_name=tool_name,
                status=InstallStatus.SUCCESS,
                message="Uninstalled successfully"
            )
        else:
            self.logger.error(f"✗ Failed to uninstall {tool_name}")
            return InstallResult(
                tool_name=tool_name,
                status=InstallStatus.FAILED,
                message="Uninstall failed"
            )
    
    def get_installation_summary(self, results: Dict[str, InstallResult]) -> Dict[str, int]:
        """
        Generate summary statistics from installation results
        
        Args:
            results: Dictionary of installation results
        
        Returns:
            Dictionary with counts for each status
        """
        summary = {
            'total': len(results),
            'success': 0,
            'failed': 0,
            'skipped': 0,
            'already_installed': 0
        }
        
        for result in results.values():
            if result.status == InstallStatus.SUCCESS:
                summary['success'] += 1
            elif result.status == InstallStatus.FAILED:
                summary['failed'] += 1
            elif result.status == InstallStatus.SKIPPED:
                summary['skipped'] += 1
            elif result.status == InstallStatus.ALREADY_INSTALLED:
                summary['already_installed'] += 1
        
        return summary
