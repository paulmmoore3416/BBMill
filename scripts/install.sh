#!/bin/bash
# BBMill Installation Script
# Installs BBMill and its dependencies on Linux systems

set -e

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Configuration
APP_NAME="BBMill"
APP_VERSION="0.1.0"
INSTALL_DIR="/opt/bbmill"
BIN_DIR="/usr/local/bin"
DESKTOP_DIR="/usr/share/applications"
ICON_DIR="/usr/share/icons/hicolor"

# Functions
print_header() {
    echo -e "${BLUE}================================${NC}"
    echo -e "${BLUE}  $APP_NAME Installer v$APP_VERSION${NC}"
    echo -e "${BLUE}================================${NC}"
    echo ""
}

print_success() {
    echo -e "${GREEN}✓${NC} $1"
}

print_error() {
    echo -e "${RED}✗${NC} $1"
}

print_warning() {
    echo -e "${YELLOW}⚠${NC} $1"
}

print_info() {
    echo -e "${BLUE}ℹ${NC} $1"
}

check_root() {
    if [ "$EUID" -ne 0 ] && [ "$1" == "--system" ]; then
        print_error "System installation requires root privileges"
        echo "Please run: sudo $0 $1"
        exit 1
    fi
}

detect_distro() {
    if [ -f /etc/os-release ]; then
        . /etc/os-release
        DISTRO=$ID
        VERSION=$VERSION_ID
    else
        print_error "Cannot detect Linux distribution"
        exit 1
    fi
    print_info "Detected: $DISTRO $VERSION"
}

install_dependencies() {
    print_info "Installing dependencies..."
    
    case $DISTRO in
        ubuntu|debian|linuxmint|pop)
            apt-get update
            apt-get install -y \
                python3 \
                python3-pip \
                python3-gi \
                python3-gi-cairo \
                gir1.2-gtk-4.0 \
                gir1.2-adw-1 \
                libgirepository1.0-dev \
                gcc \
                libcairo2-dev \
                pkg-config \
                python3-dev \
                adb \
                fastboot \
                usbutils \
                git
            ;;
        fedora|rhel|centos)
            dnf install -y \
                python3 \
                python3-pip \
                python3-gobject \
                gtk4 \
                libadwaita \
                cairo-gobject-devel \
                android-tools \
                usbutils \
                git
            ;;
        arch|manjaro)
            pacman -S --noconfirm \
                python \
                python-pip \
                python-gobject \
                gtk4 \
                libadwaita \
                cairo \
                android-tools \
                usbutils \
                git
            ;;
        *)
            print_warning "Unsupported distribution: $DISTRO"
            print_info "Please install dependencies manually"
            return 1
            ;;
    esac
    
    print_success "Dependencies installed"
}

install_python_deps() {
    print_info "Installing Python dependencies..."
    pip3 install -r requirements.txt --user
    print_success "Python dependencies installed"
}

setup_udev_rules() {
    print_info "Setting up USB device rules..."
    
    cat > /etc/udev/rules.d/51-blackberry.rules <<EOF
# BlackBerry Z30 USB rules
SUBSYSTEM=="usb", ATTR{idVendor}=="0fca", MODE="0666", GROUP="plugdev"
SUBSYSTEM=="usb", ATTR{idVendor}=="0fca", ATTR{idProduct}=="8001", SYMLINK+="android_adb"
SUBSYSTEM=="usb", ATTR{idVendor}=="0fca", ATTR{idProduct}=="8002", SYMLINK+="android_fastboot"
EOF
    
    udevadm control --reload-rules
    udevadm trigger
    
    print_success "USB rules configured"
}

add_user_to_groups() {
    print_info "Adding user to required groups..."
    
    if [ -n "$SUDO_USER" ]; then
        usermod -aG plugdev "$SUDO_USER"
        print_success "User added to plugdev group"
        print_warning "Please log out and log back in for group changes to take effect"
    fi
}

install_system() {
    print_info "Installing $APP_NAME system-wide..."
    
    # Create installation directory
    mkdir -p "$INSTALL_DIR"
    
    # Copy application files
    cp -r src "$INSTALL_DIR/"
    cp -r resources "$INSTALL_DIR/"
    cp -r docs "$INSTALL_DIR/"
    cp requirements.txt "$INSTALL_DIR/"
    cp README.md "$INSTALL_DIR/"
    cp LICENSE "$INSTALL_DIR/"
    
    # Create launcher script
    cat > "$BIN_DIR/bbmill" <<EOF
#!/bin/bash
cd "$INSTALL_DIR"
python3 src/main.py "\$@"
EOF
    chmod +x "$BIN_DIR/bbmill"
    
    # Create desktop entry
    mkdir -p "$DESKTOP_DIR"
    cat > "$DESKTOP_DIR/bbmill.desktop" <<EOF
[Desktop Entry]
Version=1.0
Type=Application
Name=BBMill
Comment=BlackBerry Z30 Management Suite
Exec=bbmill
Icon=bbmill
Terminal=false
Categories=Utility;System;
Keywords=blackberry;z30;android;rom;flash;
EOF
    
    # Create icon (placeholder)
    mkdir -p "$ICON_DIR/256x256/apps"
    # TODO: Add actual icon file
    
    print_success "$APP_NAME installed to $INSTALL_DIR"
    print_success "Launcher created at $BIN_DIR/bbmill"
}

install_local() {
    print_info "Setting up local installation..."
    
    # Install Python dependencies
    install_python_deps
    
    # Make main script executable
    chmod +x src/main.py
    
    # Create local launcher
    mkdir -p ~/.local/bin
    cat > ~/.local/bin/bbmill <<EOF
#!/bin/bash
cd "$(pwd)"
python3 src/main.py "\$@"
EOF
    chmod +x ~/.local/bin/bbmill
    
    print_success "Local installation complete"
    print_info "Run with: python3 src/main.py"
    print_info "Or add ~/.local/bin to PATH and run: bbmill"
}

create_config() {
    print_info "Creating configuration directory..."
    
    CONFIG_DIR="$HOME/.config/bbmill"
    mkdir -p "$CONFIG_DIR"
    mkdir -p "$CONFIG_DIR/logs"
    mkdir -p "$CONFIG_DIR/cache"
    
    print_success "Configuration directory created at $CONFIG_DIR"
}

show_completion_message() {
    echo ""
    echo -e "${GREEN}================================${NC}"
    echo -e "${GREEN}  Installation Complete!${NC}"
    echo -e "${GREEN}================================${NC}"
    echo ""
    echo "Next steps:"
    echo "1. Connect your BlackBerry Z30 via USB"
    echo "2. Enable USB Debugging on your device"
    echo "3. Run: bbmill (or python3 src/main.py)"
    echo ""
    echo "Documentation:"
    echo "  - Installation: docs/INSTALLATION.md"
    echo "  - ROM Flashing: docs/ROM_FLASHING.md"
    echo "  - User Manual: docs/USER_MANUAL.md"
    echo ""
    echo "Support:"
    echo "  - GitHub: https://github.com/yourusername/BBMill"
    echo "  - Discord: https://discord.gg/bbmill"
    echo ""
}

# Main installation flow
main() {
    print_header
    
    # Parse arguments
    SYSTEM_INSTALL=false
    if [ "$1" == "--system" ]; then
        SYSTEM_INSTALL=true
        check_root "$1"
    fi
    
    # Detect distribution
    detect_distro
    
    # Install dependencies
    if [ "$SYSTEM_INSTALL" = true ]; then
        install_dependencies
        install_python_deps
        setup_udev_rules
        add_user_to_groups
        install_system
    else
        print_info "Local installation (no root required)"
        install_local
    fi
    
    # Create configuration
    create_config
    
    # Show completion message
    show_completion_message
}

# Run main function
main "$@"

# Made with Bob
