# BBMill Installation Guide

Complete installation instructions for BBMill on various Linux distributions.

## 📋 Table of Contents

- [System Requirements](#system-requirements)
- [Ubuntu/Debian Installation](#ubuntudebian-installation)
- [Fedora Installation](#fedora-installation)
- [Arch Linux Installation](#arch-linux-installation)
- [Building from Source](#building-from-source)
- [Post-Installation Setup](#post-installation-setup)
- [Troubleshooting](#troubleshooting)

---

## 🖥️ System Requirements

### Minimum Requirements

- **OS**: Linux (kernel 4.4+)
- **CPU**: Dual-core 1.5 GHz or better
- **RAM**: 2 GB
- **Storage**: 500 MB for application + space for ROMs/apps
- **USB**: USB 2.0 port for device connection

### Recommended Requirements

- **OS**: Ubuntu 22.04 LTS or newer
- **CPU**: Quad-core 2.0 GHz or better
- **RAM**: 4 GB or more
- **Storage**: 10 GB+ for ROMs and applications
- **USB**: USB 3.0 port

### Software Requirements

- Python 3.8 or higher
- GTK 4.0
- libadwaita 1.0+
- ADB (Android Debug Bridge)
- Fastboot
- Git

---

## 🐧 Ubuntu/Debian Installation

### Method 1: Quick Install (Recommended)

```bash
# Download and run the installation script
curl -fsSL https://raw.githubusercontent.com/yourusername/BBMill/main/scripts/install.sh | bash
```

### Method 2: Manual Installation

1. **Update system packages**
```bash
sudo apt-get update
sudo apt-get upgrade -y
```

2. **Install system dependencies**
```bash
sudo apt-get install -y \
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
```

3. **Clone the repository**
```bash
git clone https://github.com/yourusername/BBMill.git
cd BBMill
```

4. **Install Python dependencies**
```bash
pip3 install -r requirements.txt
```

5. **Make the application executable**
```bash
chmod +x src/main.py
```

6. **Run BBMill**
```bash
python3 src/main.py
```

### Method 3: Install as System Application

```bash
# Run the system installation script
sudo ./scripts/install.sh --system

# Launch from application menu or terminal
bbmill
```

---

## 🎩 Fedora Installation

### Using DNF

1. **Install dependencies**
```bash
sudo dnf install -y \
    python3 \
    python3-pip \
    python3-gobject \
    gtk4 \
    libadwaita \
    cairo-gobject-devel \
    android-tools \
    usbutils \
    git
```

2. **Clone and install**
```bash
git clone https://github.com/yourusername/BBMill.git
cd BBMill
pip3 install -r requirements.txt
python3 src/main.py
```

---

## 🏔️ Arch Linux Installation

### Using Pacman

1. **Install dependencies**
```bash
sudo pacman -S \
    python \
    python-pip \
    python-gobject \
    gtk4 \
    libadwaita \
    cairo \
    android-tools \
    usbutils \
    git
```

2. **Clone and install**
```bash
git clone https://github.com/yourusername/BBMill.git
cd BBMill
pip3 install -r requirements.txt
python3 src/main.py
```

### Using AUR (Coming Soon)

```bash
yay -S bbmill
```

---

## 🔨 Building from Source

### Prerequisites

Ensure you have all development tools installed:

```bash
# Ubuntu/Debian
sudo apt-get install build-essential python3-dev

# Fedora
sudo dnf groupinstall "Development Tools"

# Arch
sudo pacman -S base-devel
```

### Build Steps

1. **Clone the repository**
```bash
git clone https://github.com/yourusername/BBMill.git
cd BBMill
```

2. **Install build dependencies**
```bash
pip3 install pyinstaller setuptools wheel
```

3. **Build standalone executable**
```bash
./scripts/build.sh
```

The executable will be created in `dist/bbmill`.

4. **Create distribution package**
```bash
./scripts/package.sh
```

This creates:
- `.deb` package for Debian/Ubuntu
- `.rpm` package for Fedora/RHEL
- `.tar.gz` archive for other distributions

---

## ⚙️ Post-Installation Setup

### 1. Configure USB Access

Add your user to the `plugdev` group for USB device access:

```bash
sudo usermod -aG plugdev $USER
```

Create udev rules for BlackBerry devices:

```bash
sudo tee /etc/udev/rules.d/51-blackberry.rules > /dev/null <<EOF
# BlackBerry Z30
SUBSYSTEM=="usb", ATTR{idVendor}=="0fca", MODE="0666", GROUP="plugdev"
EOF

# Reload udev rules
sudo udevadm control --reload-rules
sudo udevadm trigger
```

**Important**: Log out and log back in for group changes to take effect.

### 2. Enable ADB

On your BlackBerry Z30:
1. Go to **Settings** → **Security and Privacy** → **Development Mode**
2. Enable **Development Mode**
3. Enable **USB Debugging**

### 3. Verify Installation

```bash
# Check ADB connection
adb devices

# Run BBMill
python3 src/main.py
```

### 4. First Run Configuration

On first launch, BBMill will:
- Create configuration directory at `~/.config/bbmill/`
- Set up default download and backup paths
- Initialize the application database

---

## 🔧 Troubleshooting

### ADB Not Found

**Problem**: `adb: command not found`

**Solution**:
```bash
# Ubuntu/Debian
sudo apt-get install adb

# Fedora
sudo dnf install android-tools

# Arch
sudo pacman -S android-tools
```

### Device Not Detected

**Problem**: Device not showing in BBMill

**Solutions**:

1. **Check USB connection**
```bash
lsusb | grep BlackBerry
```

2. **Verify ADB can see device**
```bash
adb devices
```

3. **Check USB debugging is enabled** on device

4. **Restart ADB server**
```bash
adb kill-server
adb start-server
```

5. **Check udev rules**
```bash
ls -l /etc/udev/rules.d/51-blackberry.rules
```

### Permission Denied

**Problem**: Permission errors when accessing device

**Solution**:
```bash
# Add user to plugdev group
sudo usermod -aG plugdev $USER

# Log out and log back in
```

### GTK/Adwaita Errors

**Problem**: GTK or libadwaita not found

**Solution**:
```bash
# Ubuntu/Debian
sudo apt-get install gir1.2-gtk-4.0 gir1.2-adw-1

# Fedora
sudo dnf install gtk4 libadwaita

# Arch
sudo pacman -S gtk4 libadwaita
```

### Python Module Errors

**Problem**: Missing Python modules

**Solution**:
```bash
pip3 install -r requirements.txt --user
```

### Application Won't Start

**Problem**: BBMill fails to launch

**Solutions**:

1. **Check Python version**
```bash
python3 --version  # Should be 3.8 or higher
```

2. **Run with verbose logging**
```bash
python3 src/main.py --verbose
```

3. **Check logs**
```bash
cat ~/.config/bbmill/logs/bbmill.log
```

4. **Reset configuration**
```bash
rm -rf ~/.config/bbmill/
python3 src/main.py
```

---

## 🆘 Getting Help

If you encounter issues not covered here:

1. **Check the FAQ**: [docs/FAQ.md](FAQ.md)
2. **Search existing issues**: [GitHub Issues](https://github.com/yourusername/BBMill/issues)
3. **Ask on Discord**: [Join our community](https://discord.gg/bbmill)
4. **Create a new issue**: Include logs and system information

---

## 🔄 Updating BBMill

### Update from Git

```bash
cd BBMill
git pull origin main
pip3 install -r requirements.txt --upgrade
```

### Update System Installation

```bash
sudo ./scripts/install.sh --update
```

---

## 🗑️ Uninstallation

### Remove Application

```bash
# If installed system-wide
sudo ./scripts/uninstall.sh

# If running from source
rm -rf ~/BBMill
```

### Remove Configuration

```bash
rm -rf ~/.config/bbmill/
```

### Remove USB Rules

```bash
sudo rm /etc/udev/rules.d/51-blackberry.rules
sudo udevadm control --reload-rules
```

---

## 📚 Next Steps

After installation:

1. Read the [User Manual](USER_MANUAL.md)
2. Learn about [ROM Flashing](ROM_FLASHING.md)
3. Explore [Available Tools](TOOLS.md)
4. Join the [Community](https://discord.gg/bbmill)

---

**Need help?** Open an issue on [GitHub](https://github.com/yourusername/BBMill/issues) or join our [Discord community](https://discord.gg/bbmill).