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
        columns = ('membership_status', 'account_status', 'alias')
        self.account_tree = ttk.Treeview(list_frame, columns=columns, show='tree headings', style='Account.Treeview')
        
        # Configure columns
        self.account_tree.heading('#0', text='Account Name')
        self.account_tree.heading('membership_status', text='Membership Status')
        self.account_tree.heading('account_status', text='Account Status')
        self.account_tree.heading('alias', text='Description')
        
        self.account_tree.column('#0', width=160, minwidth=120)
        self.account_tree.column('membership_status', width=120, minwidth=100)
        self.account_tree.column('account_status', width=110, minwidth=90)
        self.account_tree.column('alias', width=210, minwidth=150)
        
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
                                   values=('', '', 'Click "Add" to get started'))
        else:
            for account in self.accounts:
                # Format account status to include ban expiry date for temp banned accounts
                account_status_display = account.account_status
                if account.account_status == "Temp Banned" and account.ban_expiry_date:
                    # Convert MM/DD/YYYY to MM/DD/YY format
                    try:
                        parts = account.ban_expiry_date.split('/')
                        if len(parts) == 3:
                            short_year = parts[2][-2:]  # Get last 2 digits of year
                            account_status_display = f"Temped ({parts[0]}/{parts[1]}/{short_year})"
                    except:
                        account_status_display = "Temp Banned"
                
                self.account_tree.insert('', 'end', text=account.display_name,
                                       values=(account.membership_status, account_status_display, account.alias or "No description"),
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
            if account.display_name == account_name:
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
        has_valid_accounts = len(self.accounts) > 0 and any(acc.display_name != 'No accounts configured' for acc in self.accounts)
        
        self.remove_btn.configure(state='normal' if has_selection and has_valid_accounts else 'disabled')
        self.edit_btn.configure(state='normal' if has_selection and has_valid_accounts else 'disabled')
    
    def _show_add_account(self):
        """Show add account wizard"""
        self.screen_manager.show_screen("add_account_wizard")
        
    def _show_remove_account(self):
        """Show remove account confirmation"""
        if not self.selected_account:
            messagebox.showwarning("No Selection", "Please select an account to remove")
            return
        
        account_name = self.selected_account.display_name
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
        """Show Edit Account Details dialog"""
        if not self.selected_account:
            messagebox.showwarning("No Selection", "Please select an account to edit")
            return
        
        # Create edit dialog
        dialog = EditAccountDetailsDialog(self.root, self.selected_account)
        if dialog.result:
            try:
                # Update account with new values
                self.selected_account.alias = dialog.result['alias']
                self.selected_account.membership_status = dialog.result['membership_status']
                self.selected_account.account_status = dialog.result['account_status']
                self.selected_account.ban_expiry_date = dialog.result['ban_expiry_date']
                
                if self.account_service.update_account(self.selected_account):
                    self._refresh_accounts()
                else:
                    messagebox.showerror("Error", "Failed to update account")
            except Exception as e:
                messagebox.showerror("Error", f"Failed to update account: {str(e)}")
        
    def show(self):
        """Override show to refresh accounts when screen is displayed"""
        super().show()
        self._refresh_accounts()


class EditAccountDetailsDialog:
    """Dialog for editing account details: alias, membership status, and account status"""
    
    def __init__(self, parent, account):
        self.result = None
        self.account = account
        
        # Create dialog window
        self.dialog = tk.Toplevel(parent)
        self.dialog.title(f"Edit Account Details - {account.display_name}")
        self.dialog.geometry("500x420")
        self.dialog.resizable(False, False)
        
        # Center the dialog on parent window
        self.dialog.transient(parent)
        self.dialog.grab_set()
        
        # Center window
        parent.update_idletasks()
        parent_x = parent.winfo_x()
        parent_y = parent.winfo_y()
        parent_width = parent.winfo_width()
        parent_height = parent.winfo_height()
        
        dialog_width = 500
        dialog_height = 420
        
        x = parent_x + (parent_width // 2) - (dialog_width // 2)
        y = parent_y + (parent_height // 2) - (dialog_height // 2)
        
        self.dialog.geometry(f"{dialog_width}x{dialog_height}+{x}+{y}")
        
        self._create_dialog_content()
        
        # Wait for dialog to close
        self.dialog.wait_window()
    
    def _create_dialog_content(self):
        """Create the dialog content"""
        # Configure dialog background
        self.dialog.configure(bg='#2b2b2b')
        
        main_frame = tk.Frame(self.dialog, bg='#2b2b2b', padx=20, pady=15)
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Account name label
        name_label = tk.Label(main_frame, text=f"Editing: {self.account.display_name}", 
                              font=('Segoe UI', 12, 'bold'), bg='#2b2b2b', fg='#ffffff')
        name_label.pack(pady=(0, 15), anchor=tk.W)
        
        # Description/Alias field
        desc_label = tk.Label(main_frame, text="Description:", 
                             font=('Segoe UI', 10), bg='#2b2b2b', fg='#e0e0e0')
        desc_label.pack(anchor=tk.W, pady=(0, 3))
        
        self.alias_var = tk.StringVar(value=self.account.alias or "")
        alias_entry = tk.Entry(main_frame, textvariable=self.alias_var,
                              bg='#404040', fg='#ffffff', insertbackground='#ffffff',
                              font=('Segoe UI', 10), relief='flat', bd=1)
        alias_entry.pack(fill=tk.X, pady=(0, 12), ipady=4)
        
        # Membership status field
        member_label = tk.Label(main_frame, text="Membership Status:", 
                               font=('Segoe UI', 10), bg='#2b2b2b', fg='#e0e0e0')
        member_label.pack(anchor=tk.W, pady=(0, 3))
        
        self.membership_var = tk.StringVar(value=self.account.membership_status)
        membership_combo = ttk.Combobox(main_frame, textvariable=self.membership_var, 
                                       values=["Member", "Not Member"], state="readonly",
                                       font=('Segoe UI', 10))
        membership_combo.pack(fill=tk.X, pady=(0, 12), ipady=2)
        
        # Account status field
        status_label = tk.Label(main_frame, text="Account Status:", 
                               font=('Segoe UI', 10), bg='#2b2b2b', fg='#e0e0e0')
        status_label.pack(anchor=tk.W, pady=(0, 3))
        
        self.account_status_var = tk.StringVar(value=self.account.account_status)
        account_status_combo = ttk.Combobox(main_frame, textvariable=self.account_status_var, 
                                           values=["Permabanned", "Temp Banned", "Clean"], state="readonly",
                                           font=('Segoe UI', 10))
        account_status_combo.pack(fill=tk.X, pady=(0, 12), ipady=2)
        
        # Ban expiry date field (always visible, grayed out when not temp banned)
        self.ban_expiry_frame = tk.Frame(main_frame, bg='#2b2b2b')
        self.ban_expiry_frame.pack(fill=tk.X, pady=(0, 12))
        
        self.ban_date_label = tk.Label(self.ban_expiry_frame, text="Ban Expiry Date (MM/DD/YYYY):", 
                                      font=('Segoe UI', 10), bg='#2b2b2b', fg='#e0e0e0')
        self.ban_date_label.pack(anchor=tk.W, pady=(0, 3))
        
        self.ban_expiry_var = tk.StringVar(value=self.account.ban_expiry_date or "")
        self.ban_expiry_entry = tk.Entry(self.ban_expiry_frame, textvariable=self.ban_expiry_var,
                                        bg='#404040', fg='#ffffff', insertbackground='#ffffff',
                                        font=('Segoe UI', 10), relief='flat', bd=1, width=20)
        self.ban_expiry_entry.pack(anchor=tk.W, pady=(0, 3), ipady=4)
        
        self.example_label = tk.Label(self.ban_expiry_frame, text="Example: 12/31/2024", 
                                     font=('Segoe UI', 8), bg='#2b2b2b', fg='#888888')
        self.example_label.pack(anchor=tk.W, pady=(0, 3))
        
        # Bind account status change to enable/disable ban expiry field
        account_status_combo.bind('<<ComboboxSelected>>', self._on_account_status_change)
        
        # Enable/disable ban expiry field based on current status
        self._update_ban_expiry_visibility()
        
        # Buttons
        button_frame = tk.Frame(main_frame, bg='#2b2b2b')
        button_frame.pack(fill=tk.X, pady=(20, 0))
        
        # Create styled buttons
        save_btn = tk.Button(button_frame, text="Save Changes", command=self._save,
                            bg='#0d7377', fg='#ffffff', font=('Segoe UI', 10, 'bold'),
                            relief='flat', padx=15, pady=8, cursor='hand2')
        save_btn.pack(side=tk.RIGHT)
        
        cancel_btn = tk.Button(button_frame, text="Cancel", command=self._cancel,
                              bg='#555555', fg='#ffffff', font=('Segoe UI', 10),
                              relief='flat', padx=15, pady=8, cursor='hand2')
        cancel_btn.pack(side=tk.RIGHT, padx=(0, 10))
        
        # Add hover effects
        def on_save_enter(e): save_btn.configure(bg='#0a5d61')
        def on_save_leave(e): save_btn.configure(bg='#0d7377')
        def on_cancel_enter(e): cancel_btn.configure(bg='#666666')
        def on_cancel_leave(e): cancel_btn.configure(bg='#555555')
        
        save_btn.bind('<Enter>', on_save_enter)
        save_btn.bind('<Leave>', on_save_leave)
        cancel_btn.bind('<Enter>', on_cancel_enter)
        cancel_btn.bind('<Leave>', on_cancel_leave)
        
        # Focus on first field
        alias_entry.focus_set()
    
    def _on_account_status_change(self, event):
        """Handle account status change to show/hide ban expiry field"""
        self._update_ban_expiry_visibility()
    
    def _update_ban_expiry_visibility(self):
        """Enable/disable ban expiry field based on account status selection"""
        if self.account_status_var.get() == "Temp Banned":
            # Enable the field
            self.ban_date_label.configure(fg='#e0e0e0')
            self.ban_expiry_entry.configure(state='normal', bg='#404040', fg='#ffffff')
            self.example_label.configure(fg='#888888')
        else:
            # Disable and gray out the field
            self.ban_date_label.configure(fg='#666666')
            self.ban_expiry_entry.configure(state='disabled', bg='#333333', fg='#666666')
            self.example_label.configure(fg='#555555')
    
    def _save(self):
        """Save the changes"""
        self.result = {
            'alias': self.alias_var.get().strip(),
            'membership_status': self.membership_var.get(),
            'account_status': self.account_status_var.get(),
            'ban_expiry_date': self.ban_expiry_var.get().strip() if self.account_status_var.get() == "Temp Banned" else None
        }
        self.dialog.destroy()
    
    def _cancel(self):
        """Cancel the dialog"""
        self.result = None
        self.dialog.destroy()