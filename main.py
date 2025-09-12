#!/usr/bin/env python3
"""
RuneLite EZLaunch - Entry Point
A minimal, clean GUI application for managing multiple RuneLite accounts
"""

import sys
from tkinter import messagebox

def main():
    """Application entry point with error handling"""
    try:
        from src.app import RuneLiteEZLaunch
        app = RuneLiteEZLaunch()
        app.run()
    except Exception as e:
        messagebox.showerror("Application Error", 
                           f"Failed to start RuneLite EZLaunch:\n{str(e)}")
        sys.exit(1)

if __name__ == "__main__":
    main()