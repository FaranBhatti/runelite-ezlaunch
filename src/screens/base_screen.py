"""
Base screen class with common functionality
"""

import tkinter as tk
from tkinter import ttk

class BaseScreen:
    """Base class for all screens with common styling and methods"""
    
    def __init__(self, root, screen_manager):
        self.root = root
        self.screen_manager = screen_manager
        self.frame = None
        
    def show(self):
        """Display this screen"""
        if self.frame:
            self.frame.pack(fill=tk.BOTH, expand=True)
            
    def destroy(self):
        """Clean up this screen"""
        if self.frame:
            self.frame.destroy()
            
    def create_header(self, parent, title, subtitle=None):
        """Create a consistent header for screens"""
        header_frame = ttk.Frame(parent)
        header_frame.pack(fill=tk.X, pady=(0, 30))
        
        title_label = ttk.Label(header_frame, text=title, style='Header.TLabel')
        title_label.pack(anchor=tk.W)
        
        if subtitle:
            subtitle_label = ttk.Label(header_frame, text=subtitle, style='Subtitle.TLabel')
            subtitle_label.pack(anchor=tk.W, pady=(5, 0))
            
        return header_frame
    
    def create_back_button(self, parent, target_screen="main_menu"):
        """Create a consistent back button"""
        back_frame = ttk.Frame(parent)
        back_frame.pack(fill=tk.X, pady=(0, 20))
        
        back_btn = ttk.Button(back_frame, 
                             text="← Back", 
                             style='Back.TButton',
                             command=lambda: self.screen_manager.show_screen(target_screen))
        back_btn.pack(anchor=tk.W)
        
        return back_frame