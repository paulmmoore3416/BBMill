# ROM Flashing Guide for BlackBerry Z30

Comprehensive guide for flashing custom ROMs on BlackBerry Z30 devices.

## ⚠️ IMPORTANT WARNINGS

**READ THIS BEFORE PROCEEDING:**

- ⚠️ Flashing ROMs will **VOID YOUR WARRANTY**
- ⚠️ There is a risk of **BRICKING YOUR DEVICE**
- ⚠️ **BACKUP ALL DATA** before proceeding
- ⚠️ Ensure your device is **FULLY CHARGED** (80%+)
- ⚠️ Use a **RELIABLE USB CABLE** and port
- ⚠️ Do not disconnect during flashing process
- ⚠️ Follow instructions **EXACTLY** as written

**The BBMill team is not responsible for any damage to your device.**

---

## 📋 Table of Contents

- [Prerequisites](#prerequisites)
- [Backup Your Device](#backup-your-device)
- [Unlock Bootloader](#unlock-bootloader)
- [Install Custom Recovery](#install-custom-recovery)
- [Flash LineageOS](#flash-lineageos)
- [Flash Other ROMs](#flash-other-roms)
- [Troubleshooting](#troubleshooting)

---

## 🔧 Prerequisites

### Required Tools

- BBMill installed and working
- ADB and Fastboot tools
- USB cable (original BlackBerry cable recommended)
- Computer with Linux OS
- Minimum 10 GB free space

### Required Files

Download these before starting:
- Custom ROM (LineageOS, etc.)
- TWRP Recovery image
- GApps package (optional)
- Magisk (for root, optional)

### Device Requirements

- BlackBerry Z30 (any variant)
- Battery charged to 80% or higher
- USB Debugging enabled
- Development Mode enabled

---

## 💾 Backup Your Device

### Using BBMill

1. **Launch BBMill**
```bash
python3 src/main.py
```

2. **Connect your device** via USB

3. **Navigate to Dashboard** → **Quick Actions**

4. **Click "Backup Device"**

5. **Select backup options:**
   - ✅ System partition
   - ✅ Data partition
   - ✅ Applications
   - ✅ Settings
   - ✅ Media files

6. **Choose backup location** (default: `~/Documents/BBMill_Backups/`)

7. **Start backup** and wait for completion

### Manual Backup via ADB

```bash
# Backup apps and data
adb backup -apk -shared -all -f backup.ab

# Backup specific partitions
adb shell su -c "dd if=/dev/block/mmcblk0p1 of=/sdcard/boot.img"
adb pull /sdcard/boot.img

# Backup EFS (IMPORTANT!)
adb shell su -c "dd if=/dev/block/mmcblk0p12 of=/sdcard/efs.img"
adb pull /sdcard/efs.img
```

**Store backups in a safe location!**

---

## 🔓 Unlock Bootloader

### Check Bootloader Status

```bash
adb reboot bootloader
fastboot oem device-info
```

### Unlock Process

⚠️ **WARNING**: This will **ERASE ALL DATA** on your device!

1. **Enable OEM Unlocking**
   - Settings → Developer Options → OEM Unlocking

2. **Reboot to bootloader**
```bash
adb reboot bootloader
```

3. **Unlock bootloader**
```bash
fastboot oem unlock
```

4. **Confirm on device** (use volume keys to navigate, power to select)

5. **Wait for process to complete**

6. **Reboot device**
```bash
fastboot reboot
```

### Verify Unlock

```bash
adb reboot bootloader
fastboot oem device-info
# Should show: Device unlocked: true
```

---

## 🛠️ Install Custom Recovery (TWRP)

### Download TWRP

Get the latest TWRP for BlackBerry Z30:
- Official: https://twrp.me/blackberry/blackberryz30.html
- Mirror: Available in BBMill resources

### Flash TWRP

1. **Boot to bootloader**
```bash
adb reboot bootloader
```

2. **Flash TWRP recovery**
```bash
fastboot flash recovery twrp-3.x.x-z30.img
```

3. **Boot into TWRP**
```bash
fastboot boot twrp-3.x.x-z30.img
```

Or use hardware keys:
- Power off device
- Hold Volume Down + Power
- Release when TWRP logo appears

### TWRP First Boot

1. **Select language**
2. **Swipe to allow modifications**
3. **Create backup** (recommended)
4. **Wipe data** (if doing clean install)

---

## 📱 Flash LineageOS

### Preparation

1. **Download LineageOS**
   - Official: https://download.lineageos.org/z30
   - Available in BBMill → ROMs section

2. **Download GApps** (optional)
   - Recommended: MindTheGapps or NikGApps
   - Size: Nano or Micro package

3. **Transfer files to device**
```bash
adb push lineage-*.zip /sdcard/
adb push gapps-*.zip /sdcard/
```

### Flashing Process

1. **Boot into TWRP**
```bash
adb reboot recovery
```

2. **Wipe data** (Clean install)
   - Wipe → Advanced Wipe
   - Select: Dalvik/ART Cache, System, Data, Cache
   - Swipe to Wipe

3. **Install LineageOS**
   - Install → Select lineage-*.zip
   - Swipe to confirm flash
   - Wait for completion

4. **Install GApps** (optional)
   - Install → Select gapps-*.zip
   - Swipe to confirm flash
   - Wait for completion

5. **Reboot System**
   - Reboot → System
   - First boot takes 5-10 minutes

### Post-Installation

1. **Complete setup wizard**
2. **Enable Developer Options**
3. **Enable USB Debugging**
4. **Install Magisk** (for root, optional)

---

## 🎨 Flash Other ROMs

### Ubuntu Touch

1. **Download Ubuntu Touch image**
   - UBports: https://devices.ubuntu-touch.io/

2. **Install using UBports Installer**
```bash
ubports-installer
```

3. **Follow on-screen instructions**

### PostmarketOS

1. **Download PostmarketOS**
   - https://postmarketos.org/

2. **Flash using pmbootstrap**
```bash
pmbootstrap init
pmbootstrap install
pmbootstrap flasher flash_rootfs
```

### Custom ROMs

For other custom ROMs:

1. **Verify compatibility** with BlackBerry Z30
2. **Read ROM-specific instructions**
3. **Follow general flashing process**:
   - Boot to TWRP
   - Wipe data
   - Flash ROM
   - Flash GApps (if needed)
   - Reboot

---

## 🔄 Return to Stock

### Restore Stock ROM

1. **Download stock firmware**
   - BlackBerry official site
   - Available in BBMill resources

2. **Extract firmware files**

3. **Flash using fastboot**
```bash
fastboot flash boot boot.img
fastboot flash system system.img
fastboot flash userdata userdata.img
fastboot flash recovery recovery.img
```

4. **Reboot**
```bash
fastboot reboot
```

### Relock Bootloader

⚠️ Only do this with stock ROM installed!

```bash
adb reboot bootloader
fastboot oem lock
```

---

## 🐛 Troubleshooting

### Device Won't Boot

**Symptoms**: Stuck at boot logo or bootloop

**Solutions**:

1. **Boot into recovery**
```bash
# Hold Volume Down + Power
```

2. **Wipe cache and dalvik**
   - TWRP → Wipe → Advanced Wipe
   - Select Cache and Dalvik/ART Cache

3. **Factory reset**
   - TWRP → Wipe → Format Data

4. **Reflash ROM**

### Fastboot Not Working

**Problem**: Device not detected in fastboot mode

**Solutions**:

1. **Check USB cable** (use original)

2. **Try different USB port** (USB 2.0 preferred)

3. **Install fastboot drivers**
```bash
sudo apt-get install android-tools-fastboot
```

4. **Check device connection**
```bash
fastboot devices
```

### TWRP Won't Install

**Problem**: TWRP flash fails or won't boot

**Solutions**:

1. **Verify TWRP image** is for Z30

2. **Re-download TWRP** (file may be corrupted)

3. **Flash using different method**
```bash
fastboot boot twrp.img  # Boot without flashing
# Then flash from within TWRP
```

### ROM Installation Fails

**Problem**: Error during ROM flash in TWRP

**Solutions**:

1. **Verify ROM file** integrity (check MD5/SHA256)

2. **Re-download ROM** (may be corrupted)

3. **Wipe system partition**
   - TWRP → Wipe → Advanced Wipe → System

4. **Try older ROM version**

### No Signal After Flash

**Problem**: Mobile network not working

**Solutions**:

1. **Flash modem firmware**
```bash
fastboot flash modem NON-HLOS.bin
```

2. **Restore EFS backup**
```bash
adb push efs.img /sdcard/
adb shell su -c "dd if=/sdcard/efs.img of=/dev/block/mmcblk0p12"
```

3. **Check APN settings**

### Bootloader Unlock Failed

**Problem**: Cannot unlock bootloader

**Solutions**:

1. **Verify OEM unlocking** is enabled

2. **Check bootloader version**

3. **Try alternative unlock method**

4. **Contact device manufacturer**

---

## 📚 Additional Resources

### Official Documentation

- [LineageOS Wiki](https://wiki.lineageos.org/)
- [TWRP Documentation](https://twrp.me/)
- [XDA Forums - BlackBerry Z30](https://forum.xda-developers.com/c/blackberry-z30.2596/)

### Community Resources

- BBMill Discord Server
- BlackBerry Z30 Telegram Group
- Reddit: r/blackberry

### Video Tutorials

- YouTube: "BlackBerry Z30 ROM Flashing"
- BBMill YouTube Channel (coming soon)

---

## ⚖️ Legal Notice

- Flashing custom ROMs may void your warranty
- Some ROMs may not be legal in all jurisdictions
- Respect copyright and licensing terms
- Use at your own risk

---

## 🆘 Need Help?

If you encounter issues:

1. **Check this guide** thoroughly
2. **Search XDA Forums** for similar issues
3. **Ask on BBMill Discord**
4. **Create GitHub issue** with logs

**Include in help requests:**
- Device model (STA100-x)
- Current ROM/OS
- Error messages
- Steps already tried

---

**Happy Flashing! 🚀**

Remember: Patience and careful reading prevent most issues. Take your time and follow instructions exactly.