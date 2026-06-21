"""
Application Manager for BBMill
Coordinates all application components and manages application lifecycle
"""

from typing import Optional, List
from pathlib import Path
import threading

from device.device_manager import DeviceManager, DeviceInfo


class AppManager:
    """Central application manager coordinating all components"""
    
    def __init__(self, config, logger):
        self.config = config
        self.logger = logger
        
        # Initialize components
        self.device_manager = DeviceManager(logger)
        
        # State
        self.current_device: Optional[DeviceInfo] = None
        self._lock = threading.Lock()
        
        # Register device callbacks
        self.device_manager.register_callback(self._on_device_event)
        
        # Start device monitoring
        self.device_manager.start_monitoring()
        
        self.logger.info("AppManager initialized")
        
    def _on_device_event(self, event: str, device: DeviceInfo):
        """Handle device connection events"""
        with self._lock:
            if event == 'connected':
                self.logger.info(f"Device connected: {device}")
                if not self.current_device:
                    self.current_device = device
            elif event == 'disconnected':
                self.logger.info(f"Device disconnected: {device}")
                if self.current_device and self.current_device.serial == device.serial:
                    self.current_device = None
                    
    def get_connected_devices(self) -> List[DeviceInfo]:
        """Get list of connected devices"""
        return self.device_manager.get_connected_devices()
        
    def get_current_device(self) -> Optional[DeviceInfo]:
        """Get currently selected device"""
        return self.current_device
        
    def set_current_device(self, serial: str) -> bool:
        """Set current device by serial number"""
        device = self.device_manager.get_device(serial)
        if device:
            with self._lock:
                self.current_device = device
            self.logger.info(f"Current device set to: {serial}")
            return True
        return False
        
    def refresh_devices(self):
        """Refresh device list"""
        self.device_manager.refresh_devices()
        
    def cleanup(self):
        """Cleanup resources"""
        self.logger.info("Cleaning up AppManager")
        self.device_manager.stop_monitoring()

# Made with Bob
