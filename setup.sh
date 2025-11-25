#!/bin/bash

#############################################
# zen-installer v2.0 Setup Script
# Professional automated setup for WSL2
#############################################

set -e  # Exit on error

# Color codes
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
CYAN='\033[0;36m'
MAGENTA='\033[0;35m'
BOLD='\033[1m'
NC='\033[0m' # No Color

# Version
VERSION="2.0.0"

# Helper functions
print_banner() {
    echo -e "${CYAN}${BOLD}"
    echo "╔══════════════════════════════════════════════════════════╗"
    echo "║              ZEN INSTALLER v${VERSION} SETUP              ║"
    echo "║          Professional Security Toolkit Manager          ║"
    echo "╚══════════════════════════════════════════════════════════╝"
    echo -e "${NC}"
    echo ""
}

log_info() {
    echo -e "${BLUE}[INFO]${NC} $1"
}

log_success() {
    echo -e "${GREEN}[✓]${NC} $1"
}

log_warning() {
    echo -e "${YELLOW}[!]${NC} $1"
}

log_error() {
    echo -e "${RED}[✗]${NC} $1"
}

log_step() {
    echo -e "\n${MAGENTA}${BOLD}▶ $1${NC}\n"
}

# Check if running in WSL
check_wsl() {
    if grep -qi microsoft /proc/version; then
        log_success "Running in WSL environment"
        
        # Try to detect WSL2 specifically
        if grep -qi wsl2 /proc/version || grep -qi "microsoft-standard" /proc/version; then
            log_success "WSL2 detected"
        else
            log_warning "WSL version could not be determined"
        fi
        return 0
    else:
        log_warning "Not detected as WSL (proceeding anyway)"
        return 0
    fi
}

# Check if Python 3.10+ is installed
check_python() {
    if command -v python3 &> /dev/null; then
        PYTHON_VERSION=$(python3 --version | awk '{print $2}')
        PYTHON_MAJOR=$(echo $PYTHON_VERSION | cut -d. -f1)
        PYTHON_MINOR=$(echo $PYTHON_VERSION | cut -d. -f2)
        
        if [ "$PYTHON_MAJOR" -eq 3 ] && [ "$PYTHON_MINOR" -ge 10 ]; then
            log_success "Python $PYTHON_VERSION detected (compatible)"
            return 0
        else
            log_warning "Python $PYTHON_VERSION detected (3.10+ recommended)"
            return 0
        fi
    else
        log_error "Python 3 is not installed"
        log_info "Please install Python 3.10+: sudo apt install python3 python3-pip"
        return 1
    fi
}

# Check Ubuntu/Debian version
check_distro() {
    if [ -f /etc/os-release ]; then
        source /etc/os-release
        log_success "Distribution: $NAME $VERSION_ID"
        
        if [[ "$ID" == "ubuntu" ]] || [[ "$ID" == "debian" ]]; then
            log_success "Compatible distribution detected"
            return 0
        else
            log_warning "Unsupported distribution (Ubuntu/Debian recommended)"
            return 0
        fi
    else
        log_warning "Could not detect distribution"
        return 0
    fi
}

# Check if sudo is available
check_sudo() {
    if command -v sudo &> /dev/null; then
        if sudo -n true 2>/dev/null; then
            log_success "sudo is available (passwordless)"
        else
            log_success "sudo is available (may require password)"
        fi
        return 0
    else:
        log_error "sudo is not available"
        return 1
    fi
}

# Check disk space
check_disk_space() {
    AVAILABLE=$(df -BG / | tail -1 | awk '{print $4}' | sed 's/G//')
    
    if [ "$AVAILABLE" -lt 2 ]; then
        log_warning "Low disk space: ${AVAILABLE}GB available (2GB+ recommended)"
    else
        log_success "Disk space: ${AVAILABLE}GB available"
    fi
}

# Update APT packages
update_apt() {
    log_info "Updating APT package lists..."
    if sudo apt update -qq; then
        log_success "APT package lists updated"
        return 0
    else:
        log_error "Failed to update APT package lists"
        return 1
    fi
}

# Upgrade existing packages (optional)
upgrade_packages() {
    read -p "$(echo -e ${YELLOW}Would you like to upgrade existing packages? [y/N]: ${NC})" -n 1 -r
    echo
    
    if [[ $REPLY =~ ^[Yy]$ ]]; then
        log_info "Upgrading existing packages (this may take a while)..."
        if sudo apt upgrade -y; then
            log_success "Packages upgraded successfully"
            return 0
        else:
            log_warning "Package upgrade had issues (non-critical)"
            return 0
        fi
    else:
        log_info "Skipping package upgrade"
        return 0
    fi
}

# Install Python pip if not available
install_pip() {
    if command -v pip3 &> /dev/null; then
        PIP_VERSION=$(pip3 --version | awk '{print $2}')
        log_success "pip3 is already installed (version: $PIP_VERSION)"
        return 0
    else:
        log_info "Installing pip3..."
        if sudo apt install -y python3-pip; then
            log_success "pip3 installed successfully"
            return 0
        else:
            log_error "Failed to install pip3"
            return 1
        fi
    fi
}

# Upgrade pip to latest version
upgrade_pip() {
    log_info "Upgrading pip to latest version..."
    if python3 -m pip install --upgrade pip --user -q; then
        log_success "pip upgraded successfully"
        return 0
    else:
        log_warning "pip upgrade had issues (non-critical)"
        return 0
    fi
}

# Make zen_installer.py executable
make_executable() {
    if [ -f "zen_installer.py" ]; then
        chmod +x zen_installer.py
        log_success "Made zen_installer.py executable"
        return 0
    else:
        log_error "zen_installer.py not found in current directory"
        return 1
    fi
}

# Install Python dependencies
install_requirements() {
    if [ -f "requirements.txt" ]; then
        log_info "Installing Python dependencies from requirements.txt..."
        if python3 -m pip install -r requirements.txt --user -q; then
            log_success "Python dependencies installed successfully"
            return 0
        else:
            log_error "Failed to install Python dependencies"
            return 1
        fi
    else:
        log_error "requirements.txt not found"
        return 1
    fi
}

# Verify installation
verify_installation() {
    log_info "Verifying installation..."
    
    # Check if required modules can be imported
    if python3 -c "import rich, packaging" 2>/dev/null; then
        log_success "All required Python modules are available"
        return 0
    else:
        log_error "Some Python modules are missing"
        return 1
    fi
}

# Setup complete message
show_completion_message() {
    echo ""
    echo -e "${GREEN}${BOLD}╔══════════════════════════════════════════════════════════╗${NC}"
    echo -e "${GREEN}${BOLD}║                  Setup Complete! ✓                       ║${NC}"
    echo -e "${GREEN}${BOLD}╚══════════════════════════════════════════════════════════╝${NC}"
    echo ""
    echo -e "${CYAN}${BOLD}Available Commands:${NC}"
    echo ""
    echo -e "  ${YELLOW}python3 zen_installer.py${NC}                    # Interactive mode"
    echo -e "  ${YELLOW}python3 zen_installer.py --list-tools${NC}      # List all tools"
    echo -e "  ${YELLOW}python3 zen_installer.py --install nmap${NC}    # Install specific tool"
    echo -e "  ${YELLOW}python3 zen_installer.py --install-all${NC}     # Install all tools"
    echo -e "  ${YELLOW}python3 zen_installer.py --update-tools${NC}    # Update installed tools"
    echo -e "  ${YELLOW}python3 zen_installer.py --check-environment${NC} # Verify system"
    echo ""
    echo -e "${CYAN}${BOLD}Next Steps:${NC}"
    echo ""
    echo -e "  1. Run: ${GREEN}python3 zen_installer.py --check-environment${NC}"
    echo -e "  2. Then: ${GREEN}python3 zen_installer.py --interactive${NC}"
    echo ""
    echo -e "${MAGENTA}${BOLD}Documentation:${NC} See README.md for detailed information"
    echo ""
}

# Main execution
main() {
    print_banner
    
    # System checks
    log_step "Step 1/7: System Environment Checks"
    check_wsl || true
    check_distro || true
    check_python || exit 1
    check_sudo || exit 1
    check_disk_space || true
    
    # Update system
    log_step "Step 2/7: Update Package Manager"
    update_apt || exit 1
    
    # Optional upgrade
    log_step "Step 3/7: System Package Upgrade"
    upgrade_packages || true
    
    # Install pip
    log_step "Step 4/7: Install pip Package Manager"
    install_pip || exit 1
    upgrade_pip || true
    
    # Setup installer
    log_step "Step 5/7: Setup zen-installer Files"
    make_executable || exit 1
    
    # Install Python dependencies
    log_step "Step 6/7: Install Python Dependencies"
    install_requirements || exit 1
    verify_installation || exit 1
    
    # Completion
    log_step "Step 7/7: Finalize Setup"
    log_success "All setup steps completed successfully!"
    
    show_completion_message
}

# Run main function
main
