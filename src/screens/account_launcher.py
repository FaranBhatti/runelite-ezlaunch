"""
Account launcher screen - view and launch configured accounts
"""

import tkinter as tk
from tkinter import ttk
from .base_screen import BaseScreen
from ..config.constants import MAIN_PADDING

class AccountLauncherScreen(BaseScreen):
    """Screen for viewing and launching configured accounts"""
    
    def __init__(self, root, screen_manager):
        super().__init__(root, screen_manager)
        self.create_interface()
        
    def create_interface(self):
        """Create the account launcher interface"""
        self.frame = ttk.Frame(self.root, padding=MAIN_PADDING)
        
        # Header
        self.create_header(self.frame, "Launch Accounts", "Select an account to launch")
        
        # Back button
        self.create_back_button(self.frame)
        
        # Account display area
        self._create_account_display()
        
        # Action buttons
        self._create_action_buttons()
        
    def _create_account_display(self):
        """Create the account display area"""
        content_frame = ttk.LabelFrame(self.frame, text="Configured Accounts", padding="20")
        content_frame.pack(fill=tk.BOTH, expand=True, pady=(0, 20))
        
        # Placeholder for account list
        placeholder_label = ttk.Label(content_frame, 
                                     text="No accounts configured yet\n\nClick 'Manage Accounts' to add your first account",
                                     style='Placeholder.TLabel',
                                     justify=tk.CENTER)
        placeholder_label.pack(expand=True)
        
    def _create_action_buttons(self):
        """Create action buttons at bottom of screen"""
        action_frame = ttk.Frame(self.frame)
        action_frame.pack(fill=tk.X)
        
        # Refresh button (left side)
        refresh_btn = ttk.Button(action_frame, 
                                text="Refresh", 
                                style='Secondary.TButton',
                                command=self._refresh_accounts)
        refresh_btn.pack(side=tk.LEFT)
        
        # Manage accounts button (right side)
        manage_btn = ttk.Button(action_frame, 
                               text="Manage Accounts", 
                               style='Primary.TButton',
                               command=lambda: self.screen_manager.show_screen("account_manager"))
        manage_btn.pack(side=tk.RIGHT)
        
    def _refresh_accounts(self):
        """Refresh the account list"""
        # Placeholder for future account refresh functionality
        pass