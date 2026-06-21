"""
Device Manager for BlackBerry Z30
Handles device detection, connection, and communication via ADB/Fastboot
"""

import subprocess
import re
import threading
import time
from typing import List, Optional, Dict, Callable, Any
from dataclasses import dataclass
from enum import Enum


class DeviceState(Enum):
    """Device connection states"""
    DISCONNECTED = "disconnected"
    CONNECTED = "connected"
    UNAUTHORIZED = "unauthorized"
    OFFLINE = "offline"
    BOOTLOADER = "bootloader"
    RECOVERY = "recovery"
    SIDELOAD = "sideload"


@dataclass
class DeviceInfo:
    """BlackBerry Z30 device information"""
    serial: str
    model: str = "Unknown"
    manufacturer: str = "BlackBerry"
    android_version: str = "Unknown"
    bb10_version: str = "Unknown"
    build_number: str = "Unknown"
    state: DeviceState = DeviceState.DISCONNECTED
    battery_level: int = 0
    battery_status: str = "Unknown"
    storage_total: int = 0
    storage_used: int = 0
    storage_free: int = 0
    is_rooted: bool = False
    bootloader_unlocked: bool = False
    
    def __str__(self) -> str:
        return f"BlackBerry Z30 ({self.serial}) - {self.state.value}"


class DeviceManager:
    """Manages BlackBerry Z30 device connections and operations"""
    
    # BlackBerry Z30 identifiers
    Z30_MODELS = ["STA100-1", "STA100-2", "STA100-3", "STA100-5", "STA100-6"]
    Z30_VENDOR_ID = "0fca"  # BlackBerry vendor ID
    
    def __init__(self, logger=None):
        self.logger = logger
        self.devices: Dict[str, DeviceInfo] = {}
        self.monitoring = False
        self.monitor_thread = None
        self.callbacks: List[Callable] = []
        
        # Check for required tools
        self._check_dependencies()
        
    def _check_dependencies(self) -> bool:
        """Check if ADB and Fastboot are available"""
        try:
            # Check ADB
            result = subprocess.run(
                ['adb', 'version'],
                capture_output=True,
                text=True,
                timeout=5
            )
            if result.returncode == 0:
                if self.logger:
                    self.logger.info(f"ADB found: {result.stdout.split()[4]}")
            else:
                if self.logger:
                    self.logger.warning("ADB not found or not working")
                return False
                
            # Check Fastboot
            result = subprocess.run(
                ['fastboot', '--version'],
                capture_output=True,
                text=True,
                timeout=5
            )
            if result.returncode == 0:
                if self.logger:
                    self.logger.info("Fastboot found")
            else:
                if self.logger:
                    self.logger.warning("Fastboot not found")
                    
            return True
            
        except FileNotFoundError:
            if self.logger:
                self.logger.error("ADB/Fastboot not found. Please install android-tools")
            return False
        except Exception as e:
            if self.logger:
                self.logger.error(f"Error checking dependencies: {e}")
            return False
            
    def start_monitoring(self, interval: float = 2.0):
        """Start monitoring for device connections"""
        if self.monitoring:
            return
            
        self.monitoring = True
        self.monitor_thread = threading.Thread(
            target=self._monitor_devices,
            args=(interval,),
            daemon=True
        )
        self.monitor_thread.start()
        
        if self.logger:
            self.logger.info("Device monitoring started")
            
    def stop_monitoring(self):
        """Stop monitoring for device connections"""
        self.monitoring = False
        if self.monitor_thread:
            self.monitor_thread.join(timeout=5)
            
        if self.logger:
            self.logger.info("Device monitoring stopped")
            
    def _monitor_devices(self, interval: float):
        """Monitor thread for device connections"""
        while self.monitoring:
            self.refresh_devices()
            time.sleep(interval)
            
    def refresh_devices(self) -> List[DeviceInfo]:
        """Refresh list of connected devices"""
        try:
            # Get ADB devices
            result = subprocess.run(
                ['adb', 'devices', '-l'],
                capture_output=True,
                text=True,
                timeout=5
            )
            
            if result.returncode != 0:
                return []
                
            current_serials = set()
            lines = result.stdout.strip().split('\n')[1:]  # Skip header
            
            for line in lines:
                if not line.strip():
                    continue
                    
                parts = line.split()
                if len(parts) < 2:
                    continue
                    
                serial = parts[0]
                state_str = parts[1]
                
                # Parse state
                state = DeviceState.DISCONNECTED
                if state_str == 'device':
                    state = DeviceState.CONNECTED
                elif state_str == 'unauthorized':
                    state = DeviceState.UNAUTHORIZED
                elif state_str == 'offline':
                    state = DeviceState.OFFLINE
                    
                current_serials.add(serial)
                
                # Check if this is a new device or state changed
                if serial not in self.devices or self.devices[serial].state != state:
                    device_info = self._get_device_info(serial, state)
                    
                    # Verify it's a BlackBerry Z30
                    if self._is_blackberry_z30(device_info):
                        self.devices[serial] = device_info
                        self._notify_callbacks('connected', device_info)
                        
                        if self.logger:
                            self.logger.info(f"BlackBerry Z30 detected: {serial}")
                            
            # Check for disconnected devices
            disconnected = set(self.devices.keys()) - current_serials
            for serial in disconnected:
                device_info = self.devices[serial]
                device_info.state = DeviceState.DISCONNECTED
                self._notify_callbacks('disconnected', device_info)
                
                if self.logger:
                    self.logger.info(f"Device disconnected: {serial}")
                    
                del self.devices[serial]
                
            return list(self.devices.values())
            
        except Exception as e:
            if self.logger:
                self.logger.error(f"Error refreshing devices: {e}")
            return []
            
    def _get_device_info(self, serial: str, state: DeviceState) -> DeviceInfo:
        """Get detailed information about a device"""
        info = DeviceInfo(serial=serial, state=state)
        
        if state != DeviceState.CONNECTED:
            return info
            
        try:
            # Get device properties
            props = self._get_device_properties(serial)
            
            info.model = props.get('ro.product.model', 'Unknown')
            info.manufacturer = props.get('ro.product.manufacturer', 'BlackBerry')
            info.android_version = props.get('ro.build.version.release', 'Unknown')
            info.build_number = props.get('ro.build.display.id', 'Unknown')
            
            # Get battery info
            battery = self._get_battery_info(serial)
            info.battery_level = battery.get('level', 0)
            info.battery_status = battery.get('status', 'Unknown')
            
            # Get storage info
            storage = self._get_storage_info(serial)
            info.storage_total = storage.get('total', 0)
            info.storage_used = storage.get('used', 0)
            info.storage_free = storage.get('free', 0)
            
            # Check root status
            info.is_rooted = self._check_root(serial)
            
            # Check bootloader status
            info.bootloader_unlocked = self._check_bootloader_unlocked(serial)
            
        except Exception as e:
            if self.logger:
                self.logger.error(f"Error getting device info: {e}")
                
        return info
        
    def _get_device_properties(self, serial: str) -> Dict[str, str]:
        """Get device system properties"""
        props = {}
        try:
            result = subprocess.run(
                ['adb', '-s', serial, 'shell', 'getprop'],
                capture_output=True,
                text=True,
                timeout=10
            )
            
            if result.returncode == 0:
                for line in result.stdout.split('\n'):
                    match = re.match(r'\[(.*?)\]: \[(.*?)\]', line)
                    if match:
                        props[match.group(1)] = match.group(2)
                        
        except Exception as e:
            if self.logger:
                self.logger.error(f"Error getting properties: {e}")
                
        return props
        
    def _get_battery_info(self, serial: str) -> Dict[str, Any]:
        """Get battery information"""
        battery = {'level': 0, 'status': 'Unknown'}
        try:
            result = subprocess.run(
                ['adb', '-s', serial, 'shell', 'dumpsys', 'battery'],
                capture_output=True,
                text=True,
                timeout=10
            )
            
            if result.returncode == 0:
                for line in result.stdout.split('\n'):
                    if 'level:' in line:
                        battery['level'] = int(line.split(':')[1].strip())
                    elif 'status:' in line:
                        status_code = int(line.split(':')[1].strip())
                        status_map = {
                            1: 'Unknown',
                            2: 'Charging',
                            3: 'Discharging',
                            4: 'Not charging',
                            5: 'Full'
                        }
                        battery['status'] = status_map.get(status_code, 'Unknown')
                        
        except Exception as e:
            if self.logger:
                self.logger.error(f"Error getting battery info: {e}")
                
        return battery
        
    def _get_storage_info(self, serial: str) -> Dict[str, int]:
        """Get storage information in bytes"""
        storage = {'total': 0, 'used': 0, 'free': 0}
        try:
            result = subprocess.run(
                ['adb', '-s', serial, 'shell', 'df', '/data'],
                capture_output=True,
                text=True,
                timeout=10
            )
            
            if result.returncode == 0:
                lines = result.stdout.strip().split('\n')
                if len(lines) > 1:
                    parts = lines[1].split()
                    if len(parts) >= 4:
                        storage['total'] = int(parts[1]) * 1024  # Convert to bytes
                        storage['used'] = int(parts[2]) * 1024
                        storage['free'] = int(parts[3]) * 1024
                        
        except Exception as e:
            if self.logger:
                self.logger.error(f"Error getting storage info: {e}")
                
        return storage
        
    def _check_root(self, serial: str) -> bool:
        """Check if device is rooted"""
        try:
            result = subprocess.run(
                ['adb', '-s', serial, 'shell', 'su', '-c', 'id'],
                capture_output=True,
                text=True,
                timeout=5
            )
            return result.returncode == 0 and 'uid=0' in result.stdout
        except:
            return False
            
    def _check_bootloader_unlocked(self, serial: str) -> bool:
        """Check if bootloader is unlocked"""
        try:
            result = subprocess.run(
                ['adb', '-s', serial, 'shell', 'getprop', 'ro.boot.flash.locked'],
                capture_output=True,
                text=True,
                timeout=5
            )
            return result.returncode == 0 and '0' in result.stdout
        except:
            return False
            
    def _is_blackberry_z30(self, device_info: DeviceInfo) -> bool:
        """Check if device is a BlackBerry Z30"""
        # Check model number
        if any(model in device_info.model for model in self.Z30_MODELS):
            return True
            
        # Check manufacturer
        if 'blackberry' in device_info.manufacturer.lower():
            return True
            
        return False
        
    def register_callback(self, callback: Callable):
        """Register callback for device events"""
        if callback not in self.callbacks:
            self.callbacks.append(callback)
            
    def unregister_callback(self, callback: Callable):
        """Unregister callback"""
        if callback in self.callbacks:
            self.callbacks.remove(callback)
            
    def _notify_callbacks(self, event: str, device: DeviceInfo):
        """Notify all registered callbacks"""
        for callback in self.callbacks:
            try:
                callback(event, device)
            except Exception as e:
                if self.logger:
                    self.logger.error(f"Error in callback: {e}")
                    
    def get_connected_devices(self) -> List[DeviceInfo]:
        """Get list of currently connected devices"""
        return [d for d in self.devices.values() if d.state == DeviceState.CONNECTED]
        
    def get_device(self, serial: str) -> Optional[DeviceInfo]:
        """Get device by serial number"""
        return self.devices.get(serial)
        
    def execute_adb_command(self, serial: str, command: List[str], timeout: int = 30) -> tuple:
        """Execute ADB command on device"""
        try:
            cmd = ['adb', '-s', serial] + command
            result = subprocess.run(
                cmd,
                capture_output=True,
                text=True,
                timeout=timeout
            )
            return result.returncode, result.stdout, result.stderr
        except Exception as e:
            if self.logger:
                self.logger.error(f"Error executing ADB command: {e}")
            return -1, "", str(e)

# Made with Bob
