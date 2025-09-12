"""
Screen navigation and management system
"""

from tkinter import messagebox

class ScreenManager:
    """Manages navigation between the three main screens"""
    
    def __init__(self, root):
        self.root = root
        self.current_screen = None
        self.screens = {}
        
    def register_screen(self, name, screen_class):
        """Register a screen class for navigation"""
        self.screens[name] = screen_class
        
    def show_screen(self, name, **kwargs):
        """Navigate to a specific screen"""
        # Clean up current screen
        if self.current_screen:
            self.current_screen.destroy()
            
        # Create and show new screen
        if name in self.screens:
            self.current_screen = self.screens[name](self.root, self, **kwargs)
            self.current_screen.show()
        else:
            messagebox.showerror("Navigation Error", f"Screen '{name}' not found")
            
    def get_current_screen(self):
        """Get the currently active screen"""
        return self.current_screen