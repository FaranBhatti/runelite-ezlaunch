"""
Account manager screen - add, remove, and manage account credentials
"""

import tkinter as tk
from tkinter import ttk, messagebox, simpledialog
from .base_screen import BaseScreen
from ..services.account_service import AccountService
from ..config.constants import MAIN_PADDING

class AccountManagerScreen(BaseScreen):
    """Screen for adding, removing, and managing accounts"""
    
    def __init__(self, root, screen_manager):
        super().__init__(root, screen_manager)
        self.account_service = AccountService()
        self.accounts = []
        self.selected_account = None
        
        self.create_interface()
        self._refresh_accounts()
        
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
        
        # Top: Account list (full width)
        self._create_account_list(content_frame)
        
        # Bottom: Actions (horizontal layout)
        self._create_action_panel(content_frame)
        
    def _create_account_list(self, parent):
        """Create the account list display"""
        list_frame = ttk.LabelFrame(parent, text="Account List", padding="15")
        list_frame.pack(fill=tk.BOTH, expand=True, pady=(0, 15))
        
        # Create treeview for account list
        columns = ('status', 'character_id', 'last_used')
        self.account_tree = ttk.Treeview(list_frame, columns=columns, show='tree headings', style='Account.Treeview')
        
        # Configure columns
        self.account_tree.heading('#0', text='Account Name')
        self.account_tree.heading('status', text='Status')
        self.account_tree.heading('character_id', text='Character ID')
        self.account_tree.heading('last_used', text='Last Used')
        
        self.account_tree.column('#0', width=150, minwidth=100)
        self.account_tree.column('status', width=80, minwidth=60)
        self.account_tree.column('character_id', width=120, minwidth=100)
        self.account_tree.column('last_used', width=120, minwidth=100)
        
        # Scrollbar
        scrollbar = ttk.Scrollbar(list_frame, orient=tk.VERTICAL, command=self.account_tree.yview)
        self.account_tree.configure(yscrollcommand=scrollbar.set)
        
        # Pack treeview and scrollbar
        self.account_tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Bind selection event
        self.account_tree.bind('<<TreeviewSelect>>', self._on_account_select)
        self.account_tree.bind('<Double-1>', self._on_account_double_click)
        
    def _create_action_panel(self, parent):
        """Create the action button panel"""
        actions_frame = ttk.LabelFrame(parent, text="Actions", padding="15")
        actions_frame.pack(fill=tk.X)
        
        self.add_btn = ttk.Button(actions_frame, 
                                 text="Add", 
                                 style='Primary.TButton',
                                 command=self._show_add_account)
        self.add_btn.pack(side=tk.LEFT, expand=True, fill=tk.X, padx=(0, 5))
        
        self.remove_btn = ttk.Button(actions_frame, 
                                    text="Remove", 
                                    style='Danger.TButton',
                                    command=self._show_remove_account,
                                    state='disabled')
        self.remove_btn.pack(side=tk.LEFT, expand=True, fill=tk.X, padx=5)
        
        self.edit_btn = ttk.Button(actions_frame, 
                                  text="Edit", 
                                  style='Secondary.TButton',
                                  command=self._show_edit_account,
                                  state='disabled')
        self.edit_btn.pack(side=tk.LEFT, expand=True, fill=tk.X, padx=5)
        
        self.validate_btn = ttk.Button(actions_frame, 
                                      text="Validate", 
                                      style='Secondary.TButton',
                                      command=self._validate_credentials,
                                      state='disabled')
        self.validate_btn.pack(side=tk.LEFT, expand=True, fill=tk.X, padx=5)
        
        self.refresh_btn = ttk.Button(actions_frame, 
                                     text="Refresh", 
                                     style='Secondary.TButton',
                                     command=self._refresh_accounts)
        self.refresh_btn.pack(side=tk.LEFT, expand=True, fill=tk.X, padx=(5, 0))
        
    def _refresh_accounts(self):
        """Refresh the account list from storage"""
        try:
            self.accounts = self.account_service.load_accounts()
            self._update_account_list()
        except Exception as e:
            messagebox.showerror("Error", f"Failed to load accounts: {str(e)}")
    
    def _update_account_list(self):
        """Update the treeview with current accounts"""
        # Clear existing items
        for item in self.account_tree.get_children():
            self.account_tree.delete(item)
        
        # Add accounts to tree
        if not self.accounts:
            # Show placeholder
            self.account_tree.insert('', 'end', text='No accounts configured', 
                                   values=('', '', 'Click "Add Account" to start'))
        else:
            for account in self.accounts:
                self.account_tree.insert('', 'end', text=account.friendly_name,
                                       values=(account.status, account.character_id, account.last_used_display),
                                       tags=(account.account_id,))
    
    def _on_account_select(self, event):
        """Handle account selection"""
        selection = self.account_tree.selection()
        if not selection:
            self.selected_account = None
            self._update_button_states()
            return
        
        item = self.account_tree.item(selection[0])
        account_name = item['text']
        
        # Find the selected account
        self.selected_account = None
        for account in self.accounts:
            if account.friendly_name == account_name:
                self.selected_account = account
                break
        
        self._update_button_states()
    
    def _on_account_double_click(self, event):
        """Handle double-click on account"""
        if self.selected_account:
            self._show_edit_account()
    
    def _update_button_states(self):
        """Update button states based on selection"""
        has_selection = self.selected_account is not None and len(self.accounts) > 0
        has_valid_accounts = len(self.accounts) > 0 and any(acc.friendly_name != 'No accounts configured' for acc in self.accounts)
        
        self.remove_btn.configure(state='normal' if has_selection and has_valid_accounts else 'disabled')
        self.edit_btn.configure(state='normal' if has_selection and has_valid_accounts else 'disabled')
        self.validate_btn.configure(state='normal' if has_selection and has_valid_accounts else 'disabled')
    
    def _show_add_account(self):
        """Show add account wizard"""
        self.screen_manager.show_screen("add_account_wizard")
        
    def _show_remove_account(self):
        """Show remove account confirmation"""
        if not self.selected_account:
            messagebox.showwarning("No Selection", "Please select an account to remove")
            return
        
        account_name = self.selected_account.friendly_name
        if messagebox.askyesno("Confirm Removal", 
                              f"Are you sure you want to remove account '{account_name}'?\n\n"
                              "This will permanently delete the stored credentials."):
            try:
                if self.account_service.remove_account(self.selected_account.account_id):
                    messagebox.showinfo("Success", f"Account '{account_name}' removed successfully")
                    self._refresh_accounts()
                else:
                    messagebox.showerror("Error", f"Failed to remove account '{account_name}'")
            except Exception as e:
                messagebox.showerror("Error", f"Failed to remove account: {str(e)}")
        
    def _show_edit_account(self):
        """Show edit account dialog"""
        if not self.selected_account:
            messagebox.showwarning("No Selection", "Please select an account to edit")
            return
        
        current_name = self.selected_account.friendly_name
        new_name = simpledialog.askstring("Edit Account", 
                                         f"Enter new name for '{current_name}':",
                                         initialvalue=current_name)
        
        if new_name and new_name.strip() and new_name.strip() != current_name:
            try:
                self.selected_account.friendly_name = new_name.strip()
                if self.account_service.update_account(self.selected_account):
                    messagebox.showinfo("Success", f"Account renamed to '{new_name}'")
                    self._refresh_accounts()
                else:
                    messagebox.showerror("Error", "Failed to update account name")
            except Exception as e:
                messagebox.showerror("Error", f"Failed to update account: {str(e)}")
        
    def _validate_credentials(self):
        """Validate account credentials"""
        if not self.selected_account:
            messagebox.showwarning("No Selection", "Please select an account to validate")
            return
        
        # Simple validation - check if required fields are present
        account = self.selected_account
        missing_fields = []
        
        if not account.character_id:
            missing_fields.append("Character ID")
        if not account.session_id:
            missing_fields.append("Session ID")
        if not account.display_name:
            missing_fields.append("Display Name")
        
        if missing_fields:
            messagebox.showwarning("Invalid Credentials", 
                                  f"Account '{account.friendly_name}' is missing required fields:\n" +
                                  "\n".join(f"• {field}" for field in missing_fields))
        else:
            messagebox.showinfo("Valid Credentials", 
                               f"Account '{account.friendly_name}' has valid credentials:\n\n"
                               f"Character ID: {account.character_id}\n"
                               f"Display Name: {account.display_name}\n"
                               f"Status: {account.status}")
    
    def show(self):
        """Override show to refresh accounts when screen is displayed"""
        super().show()
        self._refresh_accounts()