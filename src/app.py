"""
Main application class for RuneLite EZLaunch
"""

import tkinter as tk
from .managers.screen_manager import ScreenManager
from .screens.main_menu import MainMenuScreen
from .screens.account_launcher import AccountLauncherScreen
from .screens.account_manager import AccountManagerScreen
from .styles.theme import ThemeManager
from .styles.colors import RuneLiteColors
from .config.constants import (
    APP_NAME, WINDOW_WIDTH, WINDOW_HEIGHT, WINDOW_RESIZABLE
)

class RuneLiteEZLaunch:
    """Main application class following 2025 design principles"""
    
    def __init__(self):
        self.root = tk.Tk()
        self.theme_manager = ThemeManager()
        self.screen_manager = None
        
        self._setup_window()
        self._setup_theme()
        self._setup_screens()
        
    def _setup_window(self):
        """Configure main window with modern design"""
        self.root.title(APP_NAME)
        self.root.geometry(f"{WINDOW_WIDTH}x{WINDOW_HEIGHT}")
        self.root.resizable(WINDOW_RESIZABLE, WINDOW_RESIZABLE)
        
        # RuneLite dark theme background
        self.root.configure(bg=RuneLiteColors.DARKER_GRAY)
        
        # Center window on screen
        self.root.update_idletasks()
        x = (self.root.winfo_screenwidth() // 2) - (WINDOW_WIDTH // 2)
        y = (self.root.winfo_screenheight() // 2) - (WINDOW_HEIGHT // 2)
        self.root.geometry(f"{WINDOW_WIDTH}x{WINDOW_HEIGHT}+{x}+{y}")
        
    def _setup_theme(self):
        """Apply RuneLite theme styling"""
        self.theme_manager.setup_theme()
        
    def _setup_screens(self):
        """Initialize screen management system"""
        self.screen_manager = ScreenManager(self.root)
        
        # Register all screens
        self.screen_manager.register_screen("main_menu", MainMenuScreen)
        self.screen_manager.register_screen("account_launcher", AccountLauncherScreen)
        self.screen_manager.register_screen("account_manager", AccountManagerScreen)
        
        # Start with main menu
        self.screen_manager.show_screen("main_menu")
        
    def run(self):
        """Start the application"""
        self.root.mainloop()