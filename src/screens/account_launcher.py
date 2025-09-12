"""
Account launcher screen - view and launch configured accounts
"""

import tkinter as tk
from tkinter import ttk, messagebox
from .base_screen import BaseScreen
from ..services.account_service import AccountService
from ..config.constants import MAIN_PADDING

class AccountLauncherScreen(BaseScreen):
    """Screen for viewing and launching configured accounts"""
    
    def __init__(self, root, screen_manager):
        super().__init__(root, screen_manager)
        self.account_service = AccountService()
        self.accounts = []
        self.create_interface()
        self._load_accounts()
        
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
        self.content_frame = ttk.LabelFrame(self.frame, text="Configured Accounts", padding="20")
        self.content_frame.pack(fill=tk.BOTH, expand=True, pady=(0, 20))
        
        # This will be populated by _update_account_display()
        
    def _update_account_display(self):
        """Update the account display with current accounts"""
        # Clear existing content
        for widget in self.content_frame.winfo_children():
            widget.destroy()
        
        if not self.accounts:
            # Show placeholder if no accounts
            placeholder_label = ttk.Label(self.content_frame, 
                                         text="No accounts configured yet\n\nClick 'Manage Accounts' to add your first account",
                                         style='Placeholder.TLabel',
                                         justify=tk.CENTER)
            placeholder_label.pack(expand=True)
        else:
            # Create account list
            for account in self.accounts:
                account_frame = ttk.Frame(self.content_frame)
                account_frame.pack(fill=tk.X, pady=5)
                
                # Account info
                info_frame = ttk.Frame(account_frame)
                info_frame.pack(side=tk.LEFT, fill=tk.X, expand=True)
                
                name_label = ttk.Label(info_frame, text=account.display_name, 
                                     font=('Segoe UI', 12, 'bold'))
                name_label.pack(anchor=tk.W)
                
                if account.alias:
                    alias_label = ttk.Label(info_frame, text=f"({account.alias})", 
                                          style='Subtitle.TLabel')
                    alias_label.pack(anchor=tk.W)
                
                status_label = ttk.Label(info_frame, text=f"Status: {account.status}", 
                                       style='Placeholder.TLabel')
                status_label.pack(anchor=tk.W)
                
                # Launch button
                launch_btn = ttk.Button(account_frame, text="Launch", 
                                      style='Primary.TButton',
                                      command=lambda acc=account: self._launch_account(acc))
                launch_btn.pack(side=tk.RIGHT, padx=(10, 0))
        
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
        
    def _load_accounts(self):
        """Load accounts from storage"""
        try:
            self.accounts = self.account_service.load_accounts()
            self._update_account_display()
        except Exception as e:
            messagebox.showerror("Error", f"Failed to load accounts: {str(e)}")
            self.accounts = []
            self._update_account_display()
    
    def _refresh_accounts(self):
        """Refresh the account list"""
        self._load_accounts()
    
    def _launch_account(self, account):
        """Launch RuneLite with the selected account"""
        # Placeholder for launching functionality
        messagebox.showinfo("Launch Account", 
                           f"Launching account '{account.display_name}' is not yet implemented.\n\n"
                           "This will be implemented in a future update to actually launch RuneLite with the selected account credentials.")
    
    def show(self):
        """Override show to refresh accounts when screen is displayed"""
        super().show()
        self._refresh_accounts()