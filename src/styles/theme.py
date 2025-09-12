"""
Theme and styling setup for RuneLite EZLaunch
"""

from tkinter import ttk
from .colors import RuneLiteColors
from ..config.constants import (
    TITLE_FONT_SIZE, HEADER_FONT_SIZE, SUBTITLE_FONT_SIZE, 
    BODY_FONT_SIZE, BUTTON_FONT_SIZE, COPYRIGHT_FONT_SIZE,
    PRIMARY_BUTTON_PADDING, SECONDARY_BUTTON_PADDING,
    DANGER_BUTTON_PADDING, BACK_BUTTON_PADDING
)

class ThemeManager:
    """Manages application theming and styling"""
    
    def __init__(self):
        self.colors = RuneLiteColors.get_color_dict()
        
    def setup_theme(self):
        """Apply RuneLite theme colors with 2025 design principles"""
        style = ttk.Style()
        
        # Set overall theme
        style.theme_use('clam')
        
        # Configure frame backgrounds
        style.configure('TFrame', background=self.colors['darker_gray'])
        style.configure('TLabelFrame', 
                       background=self.colors['darker_gray'],
                       bordercolor=self.colors['border'],
                       lightcolor=self.colors['medium_gray'],
                       darkcolor=self.colors['border'])
        style.configure('TLabelFrame.Label', 
                       background=self.colors['darker_gray'],
                       foreground=self.colors['brand_orange'],
                       font=('Segoe UI', 10, 'bold'))
        
        # Custom frame style that matches LabelFrame interior
        style.configure('Actions.TFrame', background=self.colors['darker_gray'])
        
        self._setup_typography(style)
        self._setup_buttons(style)
        
    def _setup_typography(self, style):
        """Configure typography hierarchy with RuneLite colors"""
        
        style.configure('Title.TLabel', 
                       font=('Segoe UI', TITLE_FONT_SIZE, 'bold'), 
                       foreground=self.colors['brand_orange'],
                       background=self.colors['darker_gray'])
        
        style.configure('Header.TLabel', 
                       font=('Segoe UI', HEADER_FONT_SIZE, 'bold'), 
                       foreground=self.colors['text'],
                       background=self.colors['darker_gray'])
        
        style.configure('MainSubtitle.TLabel', 
                       font=('Segoe UI', SUBTITLE_FONT_SIZE), 
                       foreground=self.colors['light_gray'],
                       background=self.colors['darker_gray'])
        
        style.configure('Subtitle.TLabel', 
                       font=('Segoe UI', SUBTITLE_FONT_SIZE), 
                       foreground=self.colors['light_gray'],
                       background=self.colors['darker_gray'])
        
        style.configure('Placeholder.TLabel', 
                       font=('Segoe UI', BODY_FONT_SIZE), 
                       foreground=self.colors['medium_gray'],
                       background=self.colors['darker_gray'],
                       justify='center')
        
        style.configure('Copyright.TLabel', 
                       font=('Segoe UI', COPYRIGHT_FONT_SIZE), 
                       foreground=self.colors['medium_gray'],
                       background=self.colors['darker_gray'])
        
    def _setup_buttons(self, style):
        """Configure button styles with RuneLite theme"""
        
        # Primary buttons (main navigation)
        style.configure('Primary.TButton',
                       font=('Segoe UI', BUTTON_FONT_SIZE, 'bold'),
                       padding=PRIMARY_BUTTON_PADDING,
                       relief='solid',
                       background=self.colors['brand_orange'],
                       foreground=self.colors['darker_gray'],
                       bordercolor=self.colors['border'],
                       focuscolor='none',
                       borderwidth=2)
        style.map('Primary.TButton',
                  background=[('active', self.colors['ge_alch']),
                             ('pressed', self.colors['progress_inprogress'])],
                  relief=[('pressed', 'sunken'),
                         ('active', 'raised')])
        
        # Secondary buttons (utility actions)
        style.configure('Secondary.TButton',
                       font=('Segoe UI', BODY_FONT_SIZE),
                       padding=SECONDARY_BUTTON_PADDING,
                       relief='solid',
                       background=self.colors['medium_gray'],
                       foreground=self.colors['text'],
                       bordercolor=self.colors['light_gray'],
                       focuscolor='none',
                       borderwidth=2)
        style.map('Secondary.TButton',
                  background=[('active', self.colors['hover_darker']),
                             ('pressed', self.colors['hover_dark'])],
                  relief=[('pressed', 'sunken'),
                         ('active', 'raised')])
        
        # Danger buttons (destructive actions)
        style.configure('Danger.TButton',
                       font=('Segoe UI', BODY_FONT_SIZE),
                       padding=DANGER_BUTTON_PADDING,
                       relief='solid',
                       background=self.colors['progress_error'],
                       foreground=self.colors['text'],
                       bordercolor=self.colors['progress_error'],
                       focuscolor='none',
                       borderwidth=2)
        style.map('Danger.TButton',
                  background=[('active', '#FF4444'),
                             ('pressed', '#CC1111')],
                  relief=[('pressed', 'sunken'),
                         ('active', 'raised')])
        
        # Back/Navigation buttons
        style.configure('Back.TButton',
                       font=('Segoe UI', 10),
                       padding=BACK_BUTTON_PADDING,
                       relief='solid',
                       background=self.colors['dark_gray'],
                       foreground=self.colors['text'],
                       bordercolor=self.colors['medium_gray'],
                       focuscolor='none',
                       borderwidth=1)
        style.map('Back.TButton',
                  background=[('active', self.colors['hover_dark']),
                             ('pressed', self.colors['hover_darker'])],
                  relief=[('pressed', 'sunken'),
                         ('active', 'raised')])