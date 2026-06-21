#!/usr/bin/env python3
"""
BBMill - BlackBerry Z30 Management Suite
Main application entry point

A comprehensive desktop management suite for BlackBerry Z30 devices,
inspired by Samsung DeX functionality.
"""

import sys
import gi
import logging
from pathlib import Path

gi.require_version('Gtk', '4.0')
gi.require_version('Adw', '1')

from gi.repository import Gtk, Adw, GLib, Gio

# Add src directory to path for imports
sys.path.insert(0, str(Path(__file__).parent))

from core.app_manager import AppManager
from core.config import Config
from ui.main_window import MainWindow
from utils.logger import setup_logger

# Application metadata
APP_ID = "dev.bbmill.BBMill"
APP_NAME = "BBMill"
APP_VERSION = "0.1.0"
APP_DESCRIPTION = "BlackBerry Z30 Management Suite"


class BBMillApplication(Adw.Application):
    """Main application class for BBMill"""
    
    def __init__(self):
        super().__init__(
            application_id=APP_ID,
            flags=Gio.ApplicationFlags.FLAGS_NONE
        )
        
        self.window = None
        self.app_manager = None
        self.config = None
        self.logger = None
        
    def do_startup(self):
        """Called once when the application starts"""
        Adw.Application.do_startup(self)
        
        # Setup logging
        self.logger = setup_logger()
        self.logger.info(f"Starting {APP_NAME} v{APP_VERSION}")
        
        # Load configuration
        self.config = Config()
        self.logger.info("Configuration loaded")
        
        # Initialize app manager
        self.app_manager = AppManager(self.config, self.logger)
        self.logger.info("Application manager initialized")
        
        # Setup application actions
        self._setup_actions()
        
        # Setup keyboard shortcuts
        self._setup_shortcuts()
        
    def do_activate(self):
        """Called when the application is activated"""
        if not self.window:
            self.window = MainWindow(
                application=self,
                app_manager=self.app_manager,
                config=self.config,
                logger=self.logger
            )
            self.logger.info("Main window created")
        
        self.window.present()
        
    def _setup_actions(self):
        """Setup application-wide actions"""
        # Quit action
        quit_action = Gio.SimpleAction.new("quit", None)
        quit_action.connect("activate", lambda *_: self.quit())
        self.add_action(quit_action)
        
        # About action
        about_action = Gio.SimpleAction.new("about", None)
        about_action.connect("activate", self._on_about)
        self.add_action(about_action)
        
        # Preferences action
        preferences_action = Gio.SimpleAction.new("preferences", None)
        preferences_action.connect("activate", self._on_preferences)
        self.add_action(preferences_action)
        
        # Refresh devices action
        refresh_action = Gio.SimpleAction.new("refresh", None)
        refresh_action.connect("activate", self._on_refresh)
        self.add_action(refresh_action)
        
        self.logger.debug("Application actions setup complete")
        
    def _setup_shortcuts(self):
        """Setup keyboard shortcuts"""
        self.set_accels_for_action("app.quit", ["<Ctrl>Q"])
        self.set_accels_for_action("app.preferences", ["<Ctrl>comma"])
        self.set_accels_for_action("app.refresh", ["<Ctrl>R", "F5"])
        self.set_accels_for_action("win.show-help-overlay", ["<Ctrl>question"])
        
        self.logger.debug("Keyboard shortcuts configured")
        
    def _on_about(self, action, param):
        """Show about dialog"""
        about = Adw.AboutWindow(
            transient_for=self.window,
            application_name=APP_NAME,
            application_icon=APP_ID,
            developer_name="BBMill Development Team",
            version=APP_VERSION,
            developers=["BBMill Contributors"],
            copyright="© 2026 BBMill Project",
            license_type=Gtk.License.MIT_X11,
            website="https://github.com/yourusername/BBMill",
            issue_url="https://github.com/yourusername/BBMill/issues",
            comments=APP_DESCRIPTION
        )
        about.present()
        
    def _on_preferences(self, action, param):
        """Show preferences dialog"""
        if self.window:
            self.window.show_preferences()
            
    def _on_refresh(self, action, param):
        """Refresh device list"""
        if self.window:
            self.window.refresh_devices()
            
    def do_shutdown(self):
        """Called when the application is shutting down"""
        self.logger.info("Shutting down BBMill")
        
        # Cleanup
        if self.app_manager:
            self.app_manager.cleanup()
            
        Adw.Application.do_shutdown(self)


def main():
    """Main entry point"""
    # Check Python version
    if sys.version_info < (3, 8):
        print("Error: Python 3.8 or higher is required")
        sys.exit(1)
        
    # Create and run application
    app = BBMillApplication()
    return app.run(sys.argv)


if __name__ == "__main__":
    sys.exit(main())

# Made with Bob
