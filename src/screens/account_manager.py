"""
Account manager screen - add, remove, and manage account credentials
"""

import tkinter as tk
from tkinter import ttk, messagebox
from .base_screen import BaseScreen
from ..config.constants import MAIN_PADDING

class AccountManagerScreen(BaseScreen):
    """Screen for adding, removing, and managing accounts"""
    
    def __init__(self, root, screen_manager):
        super().__init__(root, screen_manager)
        self.create_interface()
        
    def create_interface(self):
        """Create the account manager interface"""
        self.frame = ttk.Frame(self.root, padding=MAIN_PADDING)
        
        # Header
        self.create_header(self.frame, "Manage Accounts", "Add, remove, and configure your Runescape accounts")
        
        # Back button
        self.create_back_button(self.frame)
        
        # Account management area
        self._create_management_area()
        
    def _create_management_area(self):
        """Create the account management interface"""
        content_frame = ttk.Frame(self.frame)
        content_frame.pack(fill=tk.BOTH, expand=True, pady=(0, 20))
        
        # Left side: Account list
        self._create_account_list(content_frame)
        
        # Right side: Actions
        self._create_action_panel(content_frame)
        
    def _create_account_list(self, parent):
        """Create the account list display"""
        list_frame = ttk.LabelFrame(parent, text="Account List", padding="15")
        list_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 10))
        
        # Placeholder account list
        placeholder_label = ttk.Label(list_frame, 
                                     text="No accounts configured",
                                     style='Placeholder.TLabel')
        placeholder_label.pack(expand=True)
        
    def _create_action_panel(self, parent):
        """Create the action button panel"""
        actions_frame = ttk.LabelFrame(parent, text="Actions", padding="15")
        actions_frame.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Action buttons
        add_btn = ttk.Button(actions_frame, 
                            text="Add Account", 
                            style='Primary.TButton',
                            command=self._show_add_account)
        add_btn.pack(fill=tk.X, pady=(0, 10))
        
        remove_btn = ttk.Button(actions_frame, 
                               text="Remove Account", 
                               style='Danger.TButton',
                               command=self._show_remove_account)
        remove_btn.pack(fill=tk.X, pady=(0, 10))
        
        edit_btn = ttk.Button(actions_frame, 
                             text="Edit Account", 
                             style='Secondary.TButton',
                             command=self._show_edit_account)
        edit_btn.pack(fill=tk.X, pady=(0, 20))
        
        validate_btn = ttk.Button(actions_frame, 
                                 text="Validate Credentials", 
                                 style='Secondary.TButton',
                                 command=self._validate_credentials)
        validate_btn.pack(fill=tk.X)
        
    def _show_add_account(self):
        """Show add account wizard"""
        messagebox.showinfo("Add Account", 
                           "Add Account wizard will be implemented in Phase 3\n\n"
                           "This will guide you through:\n"
                           "• Setting up RuneLite with --insecure-write-credentials\n"
                           "• Launching via Jagex launcher\n"
                           "• Extracting and encrypting credentials")
        
    def _show_remove_account(self):
        """Show remove account confirmation"""
        messagebox.showinfo("Remove Account", 
                           "Remove Account functionality will be implemented in Phase 3\n\n"
                           "This will safely:\n"
                           "• Remove encrypted credentials\n"
                           "• Clean up account metadata\n"
                           "• Update account list")
        
    def _show_edit_account(self):
        """Show edit account dialog"""
        messagebox.showinfo("Edit Account", 
                           "Edit Account functionality will be implemented in Phase 3\n\n"
                           "This will allow:\n"
                           "• Changing display names\n"
                           "• Updating account metadata\n"
                           "• Re-validating credentials")
        
    def _validate_credentials(self):
        """Validate account credentials"""
        messagebox.showinfo("Validate Credentials", 
                           "Credential validation will be implemented in Phase 3\n\n"
                           "This will:\n"
                           "• Test credential validity\n"
                           "• Check RuneLite compatibility\n"
                           "• Update account status")