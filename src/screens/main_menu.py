"""
Main menu screen - clean landing page with navigation
"""

import tkinter as tk
from tkinter import ttk
from .base_screen import BaseScreen
from ..config.constants import (
    APP_NAME, DEVELOPER, MAIN_PADDING, TITLE_PADDING_TOP,
    BUTTON_SPACING, COPYRIGHT_PADDING_BOTTOM, MAIN_BUTTON_EXTRA_PADDING
)

class MainMenuScreen(BaseScreen):
    """Clean main menu with two primary navigation buttons"""
    
    def __init__(self, root, screen_manager):
        super().__init__(root, screen_manager)
        self.create_interface()
        
    def create_interface(self):
        """Create the main menu interface"""
        # Main container
        self.frame = ttk.Frame(self.root, padding=MAIN_PADDING)
        
        # Title at the top
        title_frame = ttk.Frame(self.frame)
        title_frame.pack(fill=tk.X, pady=(TITLE_PADDING_TOP, 0))
        
        title_label = ttk.Label(title_frame, text=APP_NAME, style='Title.TLabel')
        title_label.pack(anchor=tk.CENTER)
        
        # Center container for buttons
        center_frame = ttk.Frame(self.frame)
        center_frame.pack(expand=True, fill=tk.BOTH)
        
        btn_frame = ttk.Frame(center_frame)
        btn_frame.place(relx=0.5, rely=0.5, anchor=tk.CENTER)
        
        # Navigation buttons
        self._create_navigation_buttons(btn_frame)
        
        # Copyright at the bottom
        self._create_copyright(self.frame)
        
    def _create_navigation_buttons(self, parent):
        """Create the main navigation buttons"""
        ipadx, ipady = MAIN_BUTTON_EXTRA_PADDING
        
        # Button 1: Launch Accounts
        launch_btn = ttk.Button(parent, 
                               text="Launch Accounts", 
                               style='Primary.TButton',
                               command=lambda: self.screen_manager.show_screen("account_launcher"))
        launch_btn.pack(pady=(0, BUTTON_SPACING), ipadx=ipadx, ipady=ipady)
        
        # Button 2: Manage Accounts  
        manage_btn = ttk.Button(parent,
                               text="Manage Accounts",
                               style='Primary.TButton', 
                               command=lambda: self.screen_manager.show_screen("account_manager"))
        manage_btn.pack(ipadx=ipadx, ipady=ipady)
        
    def _create_copyright(self, parent):
        """Create the copyright notice at bottom"""
        copyright_frame = ttk.Frame(parent)
        copyright_frame.pack(side=tk.BOTTOM, fill=tk.X, pady=(0, COPYRIGHT_PADDING_BOTTOM))
        
        copyright_text = f"© Developed by {DEVELOPER}"
        copyright_label = ttk.Label(copyright_frame, 
                                   text=copyright_text, 
                                   style='Copyright.TLabel')
        copyright_label.pack(anchor=tk.CENTER)