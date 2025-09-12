"""
Account launcher screen - view and launch configured accounts
"""

import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from .base_screen import BaseScreen
from ..services.account_service import AccountService
from ..services.launcher_service import LauncherService
from ..config.constants import MAIN_PADDING

class AccountLauncherScreen(BaseScreen):
    """Screen for viewing and launching configured accounts"""
    
    def __init__(self, root, screen_manager):
        super().__init__(root, screen_manager)
        self.account_service = AccountService()
        self.launcher_service = LauncherService()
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
        """Create the account list display (like manage accounts)"""
        list_frame = ttk.LabelFrame(self.frame, text="Select Account to Launch", padding="15")
        list_frame.pack(fill=tk.BOTH, expand=True, pady=(0, 20))
        
        # Create treeview for account list (same as manage accounts)
        columns = ('alias',)
        self.account_tree = ttk.Treeview(list_frame, columns=columns, show='tree headings')
        
        # Configure columns
        self.account_tree.heading('#0', text='Account Name')
        self.account_tree.heading('alias', text='Description')
        
        self.account_tree.column('#0', width=300, minwidth=200)
        self.account_tree.column('alias', width=300, minwidth=200)
        
        # Scrollbar
        scrollbar = ttk.Scrollbar(list_frame, orient=tk.VERTICAL, command=self.account_tree.yview)
        self.account_tree.configure(yscrollcommand=scrollbar.set)
        
        # Pack treeview and scrollbar
        self.account_tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Bind selection event
        self.account_tree.bind('<<TreeviewSelect>>', self._on_account_select)
        self.account_tree.bind('<Double-1>', self._on_account_double_click)
        
        # Store selected account
        self.selected_account = None
        
    def _update_account_display(self):
        """Update the treeview with current accounts"""
        # Clear existing items
        for item in self.account_tree.get_children():
            self.account_tree.delete(item)
        
        # Add accounts to tree
        if not self.accounts:
            # Show placeholder
            self.account_tree.insert('', 'end', text='No accounts configured', 
                                   values=('Click "Manage Accounts" to get started',))
        else:
            for account in self.accounts:
                self.account_tree.insert('', 'end', text=account.display_name,
                                       values=(account.alias or "No description",),
                                       tags=(account.account_id,))
    
    def _on_account_select(self, event):
        """Handle account selection"""
        selection = self.account_tree.selection()
        if not selection:
            self.selected_account = None
            self._update_play_button_state()
            return
        
        item = self.account_tree.item(selection[0])
        account_name = item['text']
        
        # Find the selected account
        self.selected_account = None
        for account in self.accounts:
            if account.display_name == account_name:
                self.selected_account = account
                break
        
        self._update_play_button_state()
    
    def _on_account_double_click(self, event):
        """Handle double-click to launch account"""
        if self.selected_account:
            self._launch_account(self.selected_account)
        
    def _create_action_buttons(self):
        """Create action buttons at bottom of screen"""
        action_frame = ttk.Frame(self.frame)
        action_frame.pack(fill=tk.X)
        
        # Manage Accounts button (same sizing as manage accounts buttons)
        manage_btn = ttk.Button(action_frame, 
                               text="Manage Accounts", 
                               style='Secondary.TButton',
                               command=lambda: self.screen_manager.show_screen("account_manager"))
        manage_btn.pack(side=tk.LEFT, expand=True, fill=tk.X, padx=(0, 5))
        
        # Play button (same sizing as manage accounts buttons)
        self.play_btn = ttk.Button(action_frame, 
                                  text="Play", 
                                  style='Primary.TButton',
                                  state='disabled',
                                  command=self._play_selected_account)
        self.play_btn.pack(side=tk.LEFT, expand=True, fill=tk.X, padx=(5, 0))
    
    def _update_play_button_state(self):
        """Update play button state based on selection"""
        has_selection = self.selected_account is not None and len(self.accounts) > 0
        has_valid_accounts = len(self.accounts) > 0 and any(acc.display_name != 'No accounts configured' for acc in self.accounts)
        
        if has_selection and has_valid_accounts:
            self.play_btn.configure(state='normal', text="Play")
        else:
            self.play_btn.configure(state='disabled', text="Play")
    
    def _play_selected_account(self):
        """Play the currently selected account"""
        if self.selected_account:
            self._launch_account(self.selected_account)
        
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
        try:
            # Show launching message
            self.play_btn.configure(text="Launching...", state='disabled')
            self.root.update()
            
            # Try to launch RuneLite
            success = self.launcher_service.launch_runelite(account)
            
            if success:
                # Update account service with the updated last_used timestamp
                self.account_service.update_account(account)
                messagebox.showinfo("Launch Successful", 
                                   f"RuneLite launched with account '{account.display_name}'")
                self._refresh_accounts()  # Refresh to show updated last used time
            else:
                # Launch failed, offer manual path selection
                self._handle_launch_failure(account)
                
        except Exception as e:
            messagebox.showerror("Launch Error", f"Failed to launch RuneLite: {str(e)}")
        finally:
            # Reset button state
            self.play_btn.configure(text="Play", state='normal' if self.selected_account else 'disabled')
    
    def _handle_launch_failure(self, account):
        """Handle failed launch by offering manual path selection"""
        result = messagebox.askyesno("RuneLite Not Found", 
                                   "RuneLite executable was not found automatically.\n\n"
                                   "Would you like to manually select the RuneLite executable?")
        
        if result:
            # Open file dialog to select RuneLite executable
            file_types = []
            if self.launcher_service.platform == "windows":
                file_types = [("Executable files", "*.exe"), ("All files", "*.*")]
            elif self.launcher_service.platform == "darwin":
                file_types = [("Applications", "*.app"), ("All files", "*.*")]
            else:
                file_types = [("All files", "*.*")]
            
            executable_path = filedialog.askopenfilename(
                title="Select RuneLite Executable",
                filetypes=file_types
            )
            
            if executable_path:
                # Validate the selected executable
                from pathlib import Path
                if self.launcher_service.validate_runelite_executable(Path(executable_path)):
                    # Try launching with the manual path
                    if self.launcher_service.launch_runelite_with_manual_path(account, executable_path):
                        # Update account service
                        self.account_service.update_account(account)
                        messagebox.showinfo("Launch Successful", 
                                           f"RuneLite launched with account '{account.display_name}'")
                        self._refresh_accounts()
                    else:
                        messagebox.showerror("Launch Failed", 
                                           "Failed to launch RuneLite with the selected executable.")
                else:
                    messagebox.showerror("Invalid Executable", 
                                       "The selected file does not appear to be a valid RuneLite executable.")
        else:
            messagebox.showinfo("Launch Cancelled", 
                               "Please install RuneLite or select the correct executable path.")
    
    def show(self):
        """Override show to refresh accounts when screen is displayed"""
        super().show()
        self._refresh_accounts()