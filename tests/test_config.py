"""
Tests for configuration management
"""

import pytest
import tempfile
import shutil
from pathlib import Path
import sys

# Add src to path
sys.path.insert(0, str(Path(__file__).parent.parent / 'src'))

from core.config import Config, DeviceConfig, UIConfig


class TestConfig:
    """Test configuration management"""
    
    def setup_method(self):
        """Setup test environment"""
        self.temp_dir = tempfile.mkdtemp()
        
    def teardown_method(self):
        """Cleanup test environment"""
        if Path(self.temp_dir).exists():
            shutil.rmtree(self.temp_dir)
    
    def test_config_initialization(self):
        """Test config initialization"""
        config = Config()
        assert config is not None
        assert config.device is not None
        assert config.ui is not None
        
    def test_device_config_defaults(self):
        """Test device config defaults"""
        device_config = DeviceConfig()
        assert device_config.auto_detect is True
        assert device_config.enable_adb is True
        
    def test_ui_config_defaults(self):
        """Test UI config defaults"""
        ui_config = UIConfig()
        assert ui_config.theme == "auto"
        assert ui_config.window_width == 1200
        assert ui_config.window_height == 800
        
    def test_config_save_load(self):
        """Test config save and load"""
        config = Config()
        config.device.auto_detect = False
        config.ui.theme = "dark"
        
        # Save
        assert config.save() is True
        
        # Load new instance
        config2 = Config()
        assert config2.device.auto_detect is False
        assert config2.ui.theme == "dark"
        
    def test_config_get_set(self):
        """Test config get/set methods"""
        config = Config()
        
        # Set value
        assert config.set('device', 'auto_detect', False) is True
        
        # Get value
        assert config.get('device', 'auto_detect') is False
        
    def test_config_reset(self):
        """Test config reset"""
        config = Config()
        config.device.auto_detect = False
        config.reset()
        
        assert config.device.auto_detect is True

# Made with Bob
