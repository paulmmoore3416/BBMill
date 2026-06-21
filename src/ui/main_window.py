"""
Main Window for BBMill
GTK4-based user interface with modern design
"""

import gi
gi.require_version('Gtk', '4.0')
gi.require_version('Adw', '1')

from gi.repository import Gtk, Adw, GLib, Gio
from typing import Optional

from device.device_manager import DeviceInfo, DeviceState


class MainWindow(Adw.ApplicationWindow):
    """Main application window"""
    
    def __init__(self, application, app_manager, config, logger):
        super().__init__(application=application)
        
        self.app_manager = app_manager
        self.config = config
        self.logger = logger
        
        # Window properties
        self.set_title("BBMill - BlackBerry Z30 Management Suite")
        self.set_default_size(
            self.config.ui.window_width,
            self.config.ui.window_height
        )
        
        if self.config.ui.window_maximized:
            self.maximize()
            
        # Build UI
        self._build_ui()
        
        # Start periodic updates
        GLib.timeout_add_seconds(2, self._update_device_info)
        
    def _build_ui(self):
        """Build the user interface"""
        # Main box
        main_box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL)
        self.set_content(main_box)
        
        # Header bar
        header = self._create_header_bar()
        main_box.append(header)
        
        # Content area with split view
        split_view = Adw.OverlaySplitView()
        split_view.set_show_sidebar(self.config.ui.show_sidebar)
        split_view.set_sidebar_width_fraction(0.2)
        main_box.append(split_view)
        
        # Sidebar
        sidebar = self._create_sidebar()
        split_view.set_sidebar(sidebar)
        
        # Main content
        self.content_stack = Gtk.Stack()
        self.content_stack.set_transition_type(Gtk.StackTransitionType.SLIDE_LEFT_RIGHT)
        split_view.set_content(self.content_stack)
        
        # Add pages
        self._add_dashboard_page()
        self._add_roms_page()
        self._add_apps_page()
        self._add_tools_page()
        self._add_settings_page()
        
    def _create_header_bar(self) -> Adw.HeaderBar:
        """Create header bar with controls"""
        header = Adw.HeaderBar()
        
        # Menu button
        menu_button = Gtk.MenuButton()
        menu_button.set_icon_name("open-menu-symbolic")
        menu_button.set_tooltip_text("Main Menu")
        
        # Create menu
        menu = Gio.Menu()
        menu.append("Preferences", "app.preferences")
        menu.append("About", "app.about")
        menu.append("Quit", "app.quit")
        menu_button.set_menu_model(menu)
        
        header.pack_end(menu_button)
        
        # Refresh button
        refresh_button = Gtk.Button()
        refresh_button.set_icon_name("view-refresh-symbolic")
        refresh_button.set_tooltip_text("Refresh Devices (Ctrl+R)")
        refresh_button.connect("clicked", lambda _: self.refresh_devices())
        header.pack_end(refresh_button)
        
        # Device selector
        self.device_dropdown = Gtk.DropDown()
        self.device_dropdown.set_tooltip_text("Select Device")
        header.pack_start(self.device_dropdown)
        
        return header
        
    def _create_sidebar(self) -> Gtk.Box:
        """Create navigation sidebar"""
        sidebar_box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL)
        sidebar_box.set_spacing(6)
        sidebar_box.set_margin_top(12)
        sidebar_box.set_margin_bottom(12)
        sidebar_box.set_margin_start(12)
        sidebar_box.set_margin_end(12)
        
        # Navigation list
        nav_list = Gtk.ListBox()
        nav_list.set_selection_mode(Gtk.SelectionMode.SINGLE)
        nav_list.add_css_class("navigation-sidebar")
        nav_list.connect("row-activated", self._on_nav_row_activated)
        
        # Navigation items
        nav_items = [
            ("Dashboard", "view-grid-symbolic", "dashboard"),
            ("ROMs & OS", "drive-harddisk-symbolic", "roms"),
            ("Applications", "application-x-executable-symbolic", "apps"),
            ("Tools", "applications-utilities-symbolic", "tools"),
            ("Settings", "preferences-system-symbolic", "settings"),
        ]
        
        for label, icon, page_name in nav_items:
            row = Adw.ActionRow()
            row.set_title(label)
            row.set_icon_name(icon)
            row.page_name = page_name
            nav_list.append(row)
            
        sidebar_box.append(nav_list)
        
        # Select first item
        nav_list.select_row(nav_list.get_row_at_index(0))
        
        return sidebar_box
        
    def _on_nav_row_activated(self, list_box, row):
        """Handle navigation selection"""
        if hasattr(row, 'page_name'):
            self.content_stack.set_visible_child_name(row.page_name)
            
    def _add_dashboard_page(self):
        """Add dashboard page"""
        page = Gtk.Box(orientation=Gtk.Orientation.VERTICAL)
        page.set_spacing(12)
        page.set_margin_top(24)
        page.set_margin_bottom(24)
        page.set_margin_start(24)
        page.set_margin_end(24)
        
        # Welcome banner
        banner = Adw.Banner()
        banner.set_title("Welcome to BBMill")
        banner.set_button_label("Get Started")
        page.append(banner)
        
        # Device status card
        status_group = Adw.PreferencesGroup()
        status_group.set_title("Device Status")
        status_group.set_description("Current device information")
        
        self.device_status_row = Adw.ActionRow()
        self.device_status_row.set_title("No device connected")
        self.device_status_row.set_subtitle("Connect a BlackBerry Z30 via USB")
        self.device_status_row.set_icon_name("phone-symbolic")
        status_group.add(self.device_status_row)
        
        self.battery_row = Adw.ActionRow()
        self.battery_row.set_title("Battery")
        self.battery_row.set_subtitle("--")
        self.battery_row.set_icon_name("battery-symbolic")
        status_group.add(self.battery_row)
        
        self.storage_row = Adw.ActionRow()
        self.storage_row.set_title("Storage")
        self.storage_row.set_subtitle("--")
        self.storage_row.set_icon_name("drive-harddisk-symbolic")
        status_group.add(self.storage_row)
        
        page.append(status_group)
        
        # Quick actions
        actions_group = Adw.PreferencesGroup()
        actions_group.set_title("Quick Actions")
        
        backup_row = Adw.ActionRow()
        backup_row.set_title("Backup Device")
        backup_row.set_subtitle("Create a full device backup")
        backup_row.set_icon_name("document-save-symbolic")
        backup_row.add_suffix(Gtk.Button(label="Backup", valign=Gtk.Align.CENTER))
        actions_group.add(backup_row)
        
        flash_row = Adw.ActionRow()
        flash_row.set_title("Flash ROM")
        flash_row.set_subtitle("Install a new operating system")
        flash_row.set_icon_name("media-flash-symbolic")
        flash_row.add_suffix(Gtk.Button(label="Flash", valign=Gtk.Align.CENTER))
        actions_group.add(flash_row)
        
        page.append(actions_group)
        
        # Wrap in scrolled window
        scrolled = Gtk.ScrolledWindow()
        scrolled.set_child(page)
        
        self.content_stack.add_titled(scrolled, "dashboard", "Dashboard")
        
    def _add_roms_page(self):
        """Add ROMs & OS page"""
        page = Gtk.Box(orientation=Gtk.Orientation.VERTICAL)
        page.set_spacing(12)
        page.set_margin_top(24)
        page.set_margin_bottom(24)
        page.set_margin_start(24)
        page.set_margin_end(24)
        
        # Header
        header_box = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL)
        header_box.set_spacing(12)
        
        title = Gtk.Label()
        title.set_markup("<span size='x-large' weight='bold'>ROMs & Operating Systems</span>")
        title.set_halign(Gtk.Align.START)
        header_box.append(title)
        
        page.append(header_box)
        
        # ROM categories
        categories = [
            ("LineageOS", "Official LineageOS builds for BlackBerry Z30"),
            ("OEM ROMs", "Original BlackBerry operating systems"),
            ("Linux Variants", "Ubuntu Touch, PostmarketOS, and others"),
            ("Custom ROMs", "Community-developed operating systems"),
        ]
        
        for category_name, description in categories:
            group = Adw.PreferencesGroup()
            group.set_title(category_name)
            group.set_description(description)
            
            placeholder_row = Adw.ActionRow()
            placeholder_row.set_title("No ROMs available")
            placeholder_row.set_subtitle("Add ROMs to the resources/roms directory")
            group.add(placeholder_row)
            
            page.append(group)
            
        scrolled = Gtk.ScrolledWindow()
        scrolled.set_child(page)
        
        self.content_stack.add_titled(scrolled, "roms", "ROMs")
        
    def _add_apps_page(self):
        """Add applications page"""
        page = Gtk.Box(orientation=Gtk.Orientation.VERTICAL)
        page.set_spacing(12)
        page.set_margin_top(24)
        page.set_margin_bottom(24)
        page.set_margin_start(24)
        page.set_margin_end(24)
        
        title = Gtk.Label()
        title.set_markup("<span size='x-large' weight='bold'>Application Repository</span>")
        title.set_halign(Gtk.Align.START)
        page.append(title)
        
        # App categories
        group = Adw.PreferencesGroup()
        group.set_title("Available Applications")
        group.set_description("BB10 and Android applications compatible with Z30")
        
        placeholder_row = Adw.ActionRow()
        placeholder_row.set_title("No applications available")
        placeholder_row.set_subtitle("Add apps to the resources/apps directory")
        group.add(placeholder_row)
        
        page.append(group)
        
        scrolled = Gtk.ScrolledWindow()
        scrolled.set_child(page)
        
        self.content_stack.add_titled(scrolled, "apps", "Apps")
        
    def _add_tools_page(self):
        """Add tools page"""
        page = Gtk.Box(orientation=Gtk.Orientation.VERTICAL)
        page.set_spacing(12)
        page.set_margin_top(24)
        page.set_margin_bottom(24)
        page.set_margin_start(24)
        page.set_margin_end(24)
        
        title = Gtk.Label()
        title.set_markup("<span size='x-large' weight='bold'>Tools & Utilities</span>")
        title.set_halign(Gtk.Align.START)
        page.append(title)
        
        # Tools
        tools_group = Adw.PreferencesGroup()
        tools_group.set_title("Device Tools")
        
        tools = [
            ("ADB Shell", "Open ADB shell terminal", "utilities-terminal-symbolic"),
            ("File Manager", "Browse device files", "folder-symbolic"),
            ("Bootloader", "Unlock bootloader", "security-high-symbolic"),
            ("Recovery Mode", "Boot into recovery", "system-reboot-symbolic"),
            ("Root Access", "Root device", "security-medium-symbolic"),
        ]
        
        for tool_name, description, icon in tools:
            row = Adw.ActionRow()
            row.set_title(tool_name)
            row.set_subtitle(description)
            row.set_icon_name(icon)
            row.add_suffix(Gtk.Button(label="Launch", valign=Gtk.Align.CENTER))
            tools_group.add(row)
            
        page.append(tools_group)
        
        scrolled = Gtk.ScrolledWindow()
        scrolled.set_child(page)
        
        self.content_stack.add_titled(scrolled, "tools", "Tools")
        
    def _add_settings_page(self):
        """Add settings page"""
        page = Gtk.Box(orientation=Gtk.Orientation.VERTICAL)
        page.set_spacing(12)
        page.set_margin_top(24)
        page.set_margin_bottom(24)
        page.set_margin_start(24)
        page.set_margin_end(24)
        
        title = Gtk.Label()
        title.set_markup("<span size='x-large' weight='bold'>Settings</span>")
        title.set_halign(Gtk.Align.START)
        page.append(title)
        
        # Appearance
        appearance_group = Adw.PreferencesGroup()
        appearance_group.set_title("Appearance")
        
        theme_row = Adw.ComboRow()
        theme_row.set_title("Theme")
        theme_row.set_subtitle("Choose application theme")
        string_list = Gtk.StringList()
        string_list.append("Auto")
        string_list.append("Light")
        string_list.append("Dark")
        theme_row.set_model(string_list)
        appearance_group.add(theme_row)
        
        page.append(appearance_group)
        
        # Device settings
        device_group = Adw.PreferencesGroup()
        device_group.set_title("Device")
        
        auto_detect_row = Adw.SwitchRow()
        auto_detect_row.set_title("Auto-detect devices")
        auto_detect_row.set_subtitle("Automatically detect connected devices")
        auto_detect_row.set_active(self.config.device.auto_detect)
        device_group.add(auto_detect_row)
        
        page.append(device_group)
        
        scrolled = Gtk.ScrolledWindow()
        scrolled.set_child(page)
        
        self.content_stack.add_titled(scrolled, "settings", "Settings")
        
    def _update_device_info(self) -> bool:
        """Update device information display"""
        device = self.app_manager.get_current_device()
        
        if device and device.state == DeviceState.CONNECTED:
            # Update status
            self.device_status_row.set_title(f"BlackBerry Z30 ({device.model})")
            self.device_status_row.set_subtitle(f"Serial: {device.serial}")
            
            # Update battery
            self.battery_row.set_subtitle(
                f"{device.battery_level}% - {device.battery_status}"
            )
            
            # Update storage
            total_gb = device.storage_total / (1024**3)
            used_gb = device.storage_used / (1024**3)
            free_gb = device.storage_free / (1024**3)
            self.storage_row.set_subtitle(
                f"{used_gb:.1f} GB used / {total_gb:.1f} GB total ({free_gb:.1f} GB free)"
            )
        else:
            self.device_status_row.set_title("No device connected")
            self.device_status_row.set_subtitle("Connect a BlackBerry Z30 via USB")
            self.battery_row.set_subtitle("--")
            self.storage_row.set_subtitle("--")
            
        return True  # Continue timeout
        
    def refresh_devices(self):
        """Refresh device list"""
        self.app_manager.refresh_devices()
        self._update_device_info()
        
    def show_preferences(self):
        """Show preferences dialog"""
        self.content_stack.set_visible_child_name("settings")

# Made with Bob
