#!/usr/bin/env python3
"""
zen-installer: Professional security tools installer for WSL2
A feature-rich, modular CLI tool for installing and managing Kali Linux security tools.

Version: 2.0.0
Author: zen-installer team
License: MIT
"""

import argparse
import sys
import os
from pathlib import Path
from typing import List, Dict, Optional

# Rich library for beautiful terminal output
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.progress import Progress, SpinnerColumn, TextColumn, BarColumn, TaskProgressColumn
from rich.prompt import Confirm, Prompt
from rich.tree import Tree
from rich import box
from rich.markdown import Markdown

# Import our modules
from tools import (
    SECURITY_TOOLS, 
    get_tool_by_name, 
    get_all_tool_names, 
    get_all_categories,
    get_tools_by_category,
    get_tools_requiring_root
)
from utils import (
    setup_logging,
    check_wsl2,
    check_ubuntu_version,
    check_python_version,
    check_sudo_available,
    check_pip_installed,
    get_disk_space,
    format_size,
    confirm_action,
    LOG_FILE
)
from installer import ToolInstaller, InstallStatus

# Version
__version__ = "2.0.0"

# Console for rich output
console = Console()


def print_banner():
    """Display the zen-installer banner with rich formatting"""
    banner_text = """
[bold cyan]╔══════════════════════════════════════════════════════════╗[/bold cyan]
[bold cyan]║[/bold cyan]                    [bold green]ZEN INSTALLER v2.0[/bold green]                   [bold cyan]║[/bold cyan]
[bold cyan]║[/bold cyan]          [cyan]Kali Linux Tools for WSL2 Ubuntu[/cyan]            [bold cyan]║[/bold cyan]
[bold cyan]║[/bold cyan]         [yellow]Professional Security Toolkit Manager[/yellow]        [bold cyan]║[/bold cyan]
[bold cyan]╚══════════════════════════════════════════════════════════╝[/bold cyan]
    """
    console.print(banner_text)
    console.print()


def print_ethical_warning():
    """Display ethical usage warning"""
    warning = Panel(
        "[bold yellow]⚠️  ETHICAL USE NOTICE[/bold yellow]\n\n"
        "These security tools are designed for [bold]authorized security testing only[/bold].\n\n"
        "• Always obtain [bold green]proper authorization[/bold green] before testing any systems\n"
        "• Unauthorized access to computer systems is [bold red]illegal[/bold red]\n"
        "• Use responsibly and [bold cyan]ethically[/bold cyan]\n"
        "• You are [bold]solely responsible[/bold] for your actions\n\n"
        "[dim]By using this tool, you acknowledge and accept these terms.[/dim]",
        title="[bold red]⚠️  Legal & Ethical Responsibility[/bold red]",
        border_style="red",
        box=box.DOUBLE
    )
    console.print(warning)
    console.print()




def check_environment(verbose: bool = False) -> bool:
    """
    Comprehensive environment verification with rich output
    
    Args:
        verbose: Show detailed information
    
    Returns:
        True if all checks pass
    """
    print_banner()
    
    console.print("[bold cyan]🔍 Checking Environment Requirements...[/bold cyan]\n")
    
    checks_table = Table(show_header=True, header_style="bold magenta", box=box.ROUNDED)
    checks_table.add_column("Check", style="cyan", width=30)
    checks_table.add_column("Status", width=15)
    checks_table.add_column("Details", style="dim")
    
    all_passed = True
    
    # WSL2 Check
    is_wsl2, wsl_info = check_wsl2()
    if is_wsl2:
        checks_table.add_row("WSL2 Detection", "[green]✓ PASS[/green]", wsl_info)
    else:
        checks_table.add_row("WSL2 Detection", "[yellow]⚠ WARNING[/yellow]", wsl_info)
        console.print("[yellow]Warning: This tool is designed for WSL2[/yellow]")
    
    # Ubuntu Check
    is_ubuntu, ubuntu_info = check_ubuntu_version()
    if is_ubuntu:
        checks_table.add_row("Distribution", "[green]✓ PASS[/green]", ubuntu_info)
    else:
        checks_table.add_row("Distribution", "[red]✗ FAIL[/red]", ubuntu_info)
        all_passed = False
    
    # Python Check
    is_compatible, python_info = check_python_version()
    if is_compatible:
        checks_table.add_row("Python Version", "[green]✓ PASS[/green]", python_info)
    else:
        checks_table.add_row("Python Version", "[yellow]⚠ WARNING[/yellow]", python_info)
    
    # Sudo Check
    has_sudo, sudo_info = check_sudo_available()
    if has_sudo:
        checks_table.add_row("sudo Privileges", "[green]✓ PASS[/green]", sudo_info)
    else:
        checks_table.add_row("sudo Privileges", "[red]✗ FAIL[/red]", sudo_info)
        all_passed = False
    
    # Pip Check
    has_pip, pip_info = check_pip_installed()
    if has_pip:
        checks_table.add_row("pip3", "[green]✓ PASS[/green]", pip_info)
    else:
        checks_table.add_row("pip3", "[yellow]⚠ WARNING[/yellow]", pip_info)
    
    # Disk Space Check
    total, used, free = get_disk_space()
    if free > 0:
        disk_info = f"Free: {format_size(free)} / Total: {format_size(total)}"
        if free < 1024 * 1024 * 1024:  # Less than 1GB
            checks_table.add_row("Disk Space", "[yellow]⚠ WARNING[/yellow]", disk_info + " (Low space)")
        else:
            checks_table.add_row("Disk Space", "[green]✓ PASS[/green]", disk_info)
    
    console.print(checks_table)
    console.print()
    
    if all_passed:
        console.print("[bold green]✓ All critical checks passed![/bold green]\n")
    else:
        console.print("[bold red]✗ Some critical checks failed. Please fix the issues above.[/bold red]\n")
    
    console.print(f"[dim]Log file: {LOG_FILE}[/dim]\n")
    
    return all_passed


def list_tools(show_details: bool = False):
    """
    Display all available tools with rich formatting
    
    Args:
        show_details: Show detailed information for each tool
    """
    print_banner()
    
    console.print("[bold cyan]📦 Available Security Tools[/bold cyan]\n")
    
    if show_details:
        # Detailed view with categories
        for category in get_all_categories():
            console.print(f"\n[bold yellow]▶ {category}[/bold yellow]")
            
            for tool_name in get_tools_by_category(category):
                tool = get_tool_by_name(tool_name)
                if not tool:
                    continue
                
                # Check installation status
                installer = ToolInstaller(dry_run=True)
                is_installed, version = installer.check_tool_installed(tool_name)
                
                status = "[green]✓ Installed[/green]" if is_installed else "[red]✗ Not Installed[/red]"
                version_str = f" (v{version})" if version else ""
                
                console.print(f"  [cyan]{tool.name}[/cyan] - {status}{version_str}")
                console.print(f"    [dim]{tool.description}[/dim]")
                if tool.requires_root:
                    console.print(f"    [yellow]⚠ Requires root privileges[/yellow]")
                if tool.post_install_notes:
                    console.print(f"    [dim italic]💡 {tool.post_install_notes}[/dim italic]")
                console.print()
    else:
        # Compact table view
        table = Table(show_header=True, header_style="bold magenta", box=box.ROUNDED)
        table.add_column("#", style="dim", width=4)
        table.add_column("Tool", style="cyan", width=20)
        table.add_column("Status", width=18)
        table.add_column("Category", style="yellow", width=20)
        table.add_column("Description", style="dim")
        
        installer = ToolInstaller(dry_run=True)
        
        for idx, tool_name in enumerate(get_all_tool_names(), 1):
            tool = get_tool_by_name(tool_name)
            if not tool:
                continue
            
            is_installed, version = installer.check_tool_installed(tool_name)
            
            if is_installed:
                status = "[green]✓ Installed[/green]"
                if version:
                    status += f" [dim](v{version})[/dim]"
            else:
                status = "[red]✗ Not Installed[/red]"
            
            table.add_row(
                str(idx),
                tool.name,
                status,
                tool.category,
                tool.description[:50] + "..." if len(tool.description) > 50 else tool.description
            )
        
        console.print(table)
    
    console.print()
    console.print(f"[dim]Total tools available: {len(SECURITY_TOOLS)}[/dim]\n")


def install_tools(tool_names: List[str], dry_run: bool = False, verbose: bool = False):
    """
    Install specified tools with progress tracking
    
    Args:
        tool_names: List of tool names to install
        dry_run: Simulate installation without making changes
        verbose: Show detailed output
    """
    print_banner()
    
    logger = setup_logging(verbose)
    installer = ToolInstaller(logger=logger, dry_run=dry_run)
    
    if dry_run:
        console.print("[bold yellow]🔍 DRY RUN MODE - No changes will be made[/bold yellow]\n")
    
    console.print(f"[bold cyan]📦 Installing {len(tool_names)} tool(s)...[/bold cyan]\n")
    
    # Show tools to be installed
    tools_panel = Panel(
        ", ".join([f"[cyan]{name}[/cyan]" for name in tool_names]),
        title="[bold]Tools to Install[/bold]",
        border_style="cyan"
    )
    console.print(tools_panel)
    console.print()
    
    # Install with progress bar
    results = {}
    
    with Progress(
        SpinnerColumn(),
        TextColumn("[progress.description]{task.description}"),
        BarColumn(),
        TaskProgressColumn(),
        console=console
    ) as progress:
        
        task = progress.add_task("[cyan]Installing tools...", total=len(tool_names))
        
        for tool_name in tool_names:
            progress.update(task, description=f"[cyan]Installing {tool_name}...")
            result = installer.install_tool(tool_name)
            results[tool_name] = result
            progress.advance(task)
    
    console.print()
    
    # Display results
    display_installation_results(results, dry_run)


def update_tools(tool_names: Optional[List[str]] = None, dry_run: bool = False, verbose: bool = False):
    """
    Update specified tools or all installed tools
    
    Args:
        tool_names: List of tool names to update, or None for all installed
        dry_run: Simulate update without making changes
        verbose: Show detailed output
    """
    print_banner()
    
    logger = setup_logging(verbose)
    installer = ToolInstaller(logger=logger, dry_run=dry_run)
    
    # If no tools specified, find all installed tools
    if tool_names is None:
        tool_names = []
        for name in get_all_tool_names():
            is_installed, _ = installer.check_tool_installed(name)
            if is_installed:
                tool_names.append(name)
    
    if not tool_names:
        console.print("[yellow]⚠ No tools to update[/yellow]\n")
        return
    
    if dry_run:
        console.print("[bold yellow]🔍 DRY RUN MODE - No changes will be made[/bold yellow]\n")
    
    console.print(f"[bold cyan]🔄 Updating {len(tool_names)} tool(s)...[/bold cyan]\n")
    
    # Update with progress bar
    results = {}
    
    with Progress(
        SpinnerColumn(),
        TextColumn("[progress.description]{task.description}"),
        BarColumn(),
        TaskProgressColumn(),
        console=console
    ) as progress:
        
        task = progress.add_task("[cyan]Updating tools...", total=len(tool_names))
        
        for tool_name in tool_names:
            progress.update(task, description=f"[cyan]Updating {tool_name}...")
            result = installer.update_tool(tool_name)
            results[tool_name] = result
            progress.advance(task)
    
    console.print()
    
    # Display results
    display_installation_results(results, dry_run, is_update=True)


def display_installation_results(results: Dict, dry_run: bool = False, is_update: bool = False):
    """
    Display installation/update results in a nice table
    
    Args:
        results: Dictionary of installation results
        dry_run: Whether this was a dry run
        is_update: Whether this was an update operation
    """
    operation = "Update" if is_update else "Installation"
    
    # Create results table
    results_table = Table(
        show_header=True, 
        header_style="bold magenta", 
        box=box.ROUNDED,
        title=f"[bold]{operation} Results[/bold]"
    )
    results_table.add_column("Tool", style="cyan", width=20)
    results_table.add_column("Status", width=20)
    results_table.add_column("Message", style="dim")
    results_table.add_column("Version", style="green", width=15)
    
    for tool_name, result in results.items():
        if result.status == InstallStatus.SUCCESS:
            status = "[green]✓ Success[/green]"
        elif result.status == InstallStatus.FAILED:
            status = "[red]✗ Failed[/red]"
        elif result.status == InstallStatus.SKIPPED:
            status = "[yellow]⊘ Skipped[/yellow]"
        elif result.status == InstallStatus.ALREADY_INSTALLED:
            status = "[blue]✓ Already Installed[/blue]"
        else:
            status = "[dim]Unknown[/dim]"
        
        version = result.version or "N/A"
        
        results_table.add_row(tool_name, status, result.message, version)
    
    console.print(results_table)
    console.print()
    
    # Summary
    summary = {}
    for result in results.values():
        status_key = result.status.value
        summary[status_key] = summary.get(status_key, 0) + 1
    
    summary_text = " | ".join([
        f"[green]Success: {summary.get('success', 0)}[/green]",
        f"[red]Failed: {summary.get('failed', 0)}[/red]",
        f"[yellow]Skipped: {summary.get('skipped', 0)}[/yellow]",
        f"[blue]Already Installed: {summary.get('already_installed', 0)}[/blue]"
    ])
    
    console.print(Panel(summary_text, title="[bold]Summary[/bold]", border_style="cyan"))
    console.print()
    
    if not dry_run:
        console.print(f"[dim]Log file: {LOG_FILE}[/dim]\n")


def interactive_mode():
    """Interactive menu for tool selection and installation"""
    print_banner()
    print_ethical_warning()
    
    console.print("[bold cyan]🎯 Interactive Mode[/bold cyan]\n")
    
    # Display categories
    console.print("[bold]Select a category or choose 'All Tools':[/bold]\n")
    
    categories = ["All Tools"] + get_all_categories()
    
    for idx, category in enumerate(categories, 1):
        console.print(f"  {idx}. [cyan]{category}[/cyan]")
    
    console.print()
    
    try:
        choice = Prompt.ask("Enter category number", default="1")
        category_idx = int(choice) - 1
        
        if category_idx < 0 or category_idx >= len(categories):
            console.print("[red]Invalid selection[/red]")
            return
        
        selected_category = categories[category_idx]
        
        # Get tools for selected category
        if selected_category == "All Tools":
            available_tools = get_all_tool_names()
        else:
            available_tools = get_tools_by_category(selected_category)
        
        console.print(f"\n[bold]Tools in '{selected_category}':[/bold]\n")
        
        installer = ToolInstaller(dry_run=True)
        tool_list = []
        
        for idx, tool_name in enumerate(available_tools, 1):
            tool = get_tool_by_name(tool_name)
            is_installed, _ = installer.check_tool_installed(tool_name)
            
            status = "[green]✓[/green]" if is_installed else "[red]✗[/red]"
            console.print(f"  {idx}. {status} [cyan]{tool.name}[/cyan] - [dim]{tool.description}[/dim]")
            tool_list.append(tool_name)
        
        console.print()
        
        # Ask which tools to install
        if Confirm.ask("Install all tools in this category?", default=False):
            selected_tools = tool_list
        else:
            selection = Prompt.ask(
                "Enter tool numbers to install (comma-separated) or 'all'",
                default="all"
            )
            
            if selection.lower() == 'all':
                selected_tools = tool_list
            else:
                indices = [int(x.strip()) - 1 for x in selection.split(',')]
                selected_tools = [tool_list[i] for i in indices if 0 <= i < len(tool_list)]
        
        if not selected_tools:
            console.print("[yellow]No tools selected[/yellow]")
            return
        
        # Confirm installation
        console.print(f"\n[bold]Selected tools:[/bold] {', '.join(selected_tools)}\n")
        
        if Confirm.ask("Proceed with installation?", default=True):
            install_tools(selected_tools, dry_run=False, verbose=False)
        else:
            console.print("[yellow]Installation cancelled[/yellow]")
    
    except KeyboardInterrupt:
        console.print("\n[yellow]Cancelled by user[/yellow]")
    except Exception as e:
        console.print(f"[red]Error: {e}[/red]")


def main():
    """Main entry point for zen-installer"""
    parser = argparse.ArgumentParser(
        description='zen-installer v2.0 - Professional security tools installer for WSL2',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  zen_installer.py --install-all                    Install all tools
  zen_installer.py --install nmap sqlmap            Install specific tools
  zen_installer.py --update-tools                   Update all installed tools
  zen_installer.py --list-tools                     List all available tools
  zen_installer.py --check-environment              Verify system requirements
  zen_installer.py --interactive                    Interactive mode
  zen_installer.py --dry-run --install-all          Preview installation

For more information, visit: https://github.com/yourusername/zen-installer
        """
    )
    
    parser.add_argument(
        '--install-all',
        action='store_true',
        help='Install all available tools'
    )
    
    parser.add_argument(
        '--install',
        metavar='TOOL',
        nargs='+',
        help='Install specific tools by name'
    )
    
    parser.add_argument(
        '--update-tools',
        nargs='*',
        metavar='TOOL',
        help='Update tools (all installed tools if none specified)'
    )
    
    parser.add_argument(
        '--list-tools',
        action='store_true',
        help='List all available tools and their status'
    )
    
    parser.add_argument(
        '--list-detailed',
        action='store_true',
        help='List tools with detailed information'
    )
    
    parser.add_argument(
        '--check-environment',
        action='store_true',
        help='Verify WSL2, Ubuntu, Python, and system requirements'
    )
    
    parser.add_argument(
        '--interactive',
        action='store_true',
        help='Interactive mode for tool selection'
    )
    
    parser.add_argument(
        '--dry-run',
        action='store_true',
        help='Preview actions without making changes'
    )
    
    parser.add_argument(
        '--verbose', '-v',
        action='store_true',
        help='Enable verbose output and detailed logging'
    )
    
    parser.add_argument(
        '--version',
        action='version',
        version=f'zen-installer {__version__}'
    )
    
    args = parser.parse_args()
    
    # If no arguments, show interactive mode
    if len(sys.argv) == 1:
        interactive_mode()
        sys.exit(0)
    
    try:
        # Handle different operations
        if args.check_environment:
            success = check_environment(verbose=args.verbose)
            sys.exit(0 if success else 1)
        
        elif args.list_tools or args.list_detailed:
            list_tools(show_details=args.list_detailed)
            sys.exit(0)
        
        elif args.interactive:
            interactive_mode()
            sys.exit(0)
        
        elif args.install_all:
            # Check environment first
            if not check_environment(verbose=args.verbose):
                console.print("[bold red]Environment check failed. Please fix issues above.[/bold red]")
                sys.exit(1)
            
            print_ethical_warning()
            
            if not args.dry_run:
                if not Confirm.ask("\nProceed with installation of all tools?", default=True):
                    console.print("[yellow]Installation cancelled[/yellow]")
                    sys.exit(0)
            
            tool_names = get_all_tool_names()
            install_tools(tool_names, dry_run=args.dry_run, verbose=args.verbose)
            sys.exit(0)
        
        elif args.install:
            # Check environment first
            if not check_environment(verbose=args.verbose):
                console.print("[bold red]Environment check failed. Please fix issues above.[/bold red]")
                sys.exit(1)
            
            # Validate tool names
            invalid_tools = [t for t in args.install if not get_tool_by_name(t)]
            if invalid_tools:
                console.print(f"[red]Unknown tools: {', '.join(invalid_tools)}[/red]")
                console.print("[yellow]Use --list-tools to see available tools[/yellow]")
                sys.exit(1)
            
            install_tools(args.install, dry_run=args.dry_run, verbose=args.verbose)
            sys.exit(0)
        
        elif args.update_tools is not None:
            # Check environment first
            if not check_environment(verbose=args.verbose):
                console.print("[bold red]Environment check failed. Please fix issues above.[/bold red]")
                sys.exit(1)
            
            tool_names = args.update_tools if args.update_tools else None
            update_tools(tool_names, dry_run=args.dry_run, verbose=args.verbose)
            sys.exit(0)
        
        else:
            parser.print_help()
            sys.exit(0)
    
    except KeyboardInterrupt:
        console.print("\n[yellow]⚠ Operation cancelled by user[/yellow]")
        sys.exit(130)
    except Exception as e:
        console.print(f"[bold red]✗ Unexpected error: {e}[/bold red]")
        if args.verbose:
            import traceback
            console.print(traceback.format_exc())
        sys.exit(1)


if __name__ == '__main__':
    main()
