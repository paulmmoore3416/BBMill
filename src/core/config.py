"""
Configuration management for BBMill
Handles application settings, user preferences, and persistent storage
"""

import json
import os
from pathlib import Path
from typing import Any, Dict, Optional
from dataclasses import dataclass, asdict


@dataclass
class DeviceConfig:
    """Device-specific configuration"""
    auto_detect: bool = True
    auto_connect: bool = False
    enable_adb: bool = True
    enable_fastboot: bool = True
    usb_debugging: bool = True
    screen_timeout: int = 300  # seconds


@dataclass
class UIConfig:
    """User interface configuration"""
    theme: str = "auto"  # auto, light, dark
    window_width: int = 1200
    window_height: int = 800
    window_maximized: bool = False
    show_sidebar: bool = True
    sidebar_width: int = 250
    language: str = "en"


@dataclass
class DownloadConfig:
    """Download management configuration"""
    download_path: str = ""
    max_concurrent_downloads: int = 3
    auto_verify_checksums: bool = True
    enable_torrent: bool = True
    torrent_port: int = 6881


@dataclass
class BackupConfig:
    """Backup and restore configuration"""
    backup_path: str = ""
    auto_backup_before_flash: bool = True
    include_apps: bool = True
    include_data: bool = True
    compression_enabled: bool = True


@dataclass
class AdvancedConfig:
    """Advanced settings"""
    enable_logging: bool = True
    log_level: str = "INFO"
    enable_telemetry: bool = False
    check_updates: bool = True
    developer_mode: bool = False


class Config:
    """Main configuration manager"""
    
    CONFIG_VERSION = "1.0"
    
    def __init__(self):
        self.config_dir = self._get_config_dir()
        self.config_file = self.config_dir / "config.json"
        
        # Initialize configuration sections
        self.device = DeviceConfig()
        self.ui = UIConfig()
        self.download = DownloadConfig()
        self.backup = BackupConfig()
        self.advanced = AdvancedConfig()
        
        # Set default paths
        self._set_default_paths()
        
        # Load existing configuration
        self.load()
        
    def _get_config_dir(self) -> Path:
        """Get configuration directory path"""
        if os.name == 'posix':
            # Linux/Unix
            config_home = os.environ.get('XDG_CONFIG_HOME', 
                                        os.path.expanduser('~/.config'))
            config_dir = Path(config_home) / 'bbmill'
        else:
            # Windows fallback
            config_dir = Path.home() / '.bbmill'
            
        # Create directory if it doesn't exist
        config_dir.mkdir(parents=True, exist_ok=True)
        return config_dir
        
    def _set_default_paths(self):
        """Set default paths for downloads and backups"""
        home = Path.home()
        
        # Download path
        if not self.download.download_path:
            downloads = home / 'Downloads' / 'BBMill'
            downloads.mkdir(parents=True, exist_ok=True)
            self.download.download_path = str(downloads)
            
        # Backup path
        if not self.backup.backup_path:
            backups = home / 'Documents' / 'BBMill_Backups'
            backups.mkdir(parents=True, exist_ok=True)
            self.backup.backup_path = str(backups)
            
    def load(self) -> bool:
        """Load configuration from file"""
        if not self.config_file.exists():
            # Create default configuration
            self.save()
            return True
            
        try:
            with open(self.config_file, 'r') as f:
                data = json.load(f)
                
            # Validate version
            if data.get('version') != self.CONFIG_VERSION:
                # Handle version migration if needed
                pass
                
            # Load sections
            if 'device' in data:
                self.device = DeviceConfig(**data['device'])
            if 'ui' in data:
                self.ui = UIConfig(**data['ui'])
            if 'download' in data:
                self.download = DownloadConfig(**data['download'])
            if 'backup' in data:
                self.backup = BackupConfig(**data['backup'])
            if 'advanced' in data:
                self.advanced = AdvancedConfig(**data['advanced'])
                
            return True
            
        except Exception as e:
            print(f"Error loading configuration: {e}")
            return False
            
    def save(self) -> bool:
        """Save configuration to file"""
        try:
            data = {
                'version': self.CONFIG_VERSION,
                'device': asdict(self.device),
                'ui': asdict(self.ui),
                'download': asdict(self.download),
                'backup': asdict(self.backup),
                'advanced': asdict(self.advanced)
            }
            
            with open(self.config_file, 'w') as f:
                json.dump(data, f, indent=2)
                
            return True
            
        except Exception as e:
            print(f"Error saving configuration: {e}")
            return False
            
    def reset(self):
        """Reset configuration to defaults"""
        self.device = DeviceConfig()
        self.ui = UIConfig()
        self.download = DownloadConfig()
        self.backup = BackupConfig()
        self.advanced = AdvancedConfig()
        self._set_default_paths()
        self.save()
        
    def get(self, section: str, key: str, default: Any = None) -> Any:
        """Get a configuration value"""
        try:
            section_obj = getattr(self, section)
            return getattr(section_obj, key, default)
        except AttributeError:
            return default
            
    def set(self, section: str, key: str, value: Any) -> bool:
        """Set a configuration value"""
        try:
            section_obj = getattr(self, section)
            setattr(section_obj, key, value)
            return self.save()
        except AttributeError:
            return False
            
    def get_resource_path(self, resource_type: str) -> Path:
        """Get path for resource type (roms, apps, drivers, guides)"""
        base_path = Path(__file__).parent.parent.parent / 'resources'
        resource_path = base_path / resource_type
        resource_path.mkdir(parents=True, exist_ok=True)
        return resource_path
        
    def get_cache_dir(self) -> Path:
        """Get cache directory"""
        cache_dir = self.config_dir / 'cache'
        cache_dir.mkdir(parents=True, exist_ok=True)
        return cache_dir
        
    def get_log_file(self) -> Path:
        """Get log file path"""
        log_dir = self.config_dir / 'logs'
        log_dir.mkdir(parents=True, exist_ok=True)
        return log_dir / 'bbmill.log'

# Made with Bob
