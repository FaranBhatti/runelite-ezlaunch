"""
Add Account Wizard - guided setup for adding new RuneLite accounts
"""

import tkinter as tk
from tkinter import ttk, messagebox
import threading
import os
from pathlib import Path

from .base_screen import BaseScreen
from ..services.credential_service import CredentialService
from ..services.account_service import AccountService
from ..models.account import Account
from ..config.constants import MAIN_PADDING

class AddAccountWizard(BaseScreen):
    """Multi-step wizard for adding new accounts"""
    
    def __init__(self, root, screen_manager):
        super().__init__(root, screen_manager)
        self.credential_service = CredentialService()
        self.account_service = AccountService()
        
        self.current_step = 0
        self.total_steps = 4
        
        self.create_interface()
        
    def create_interface(self):
        """Create the wizard interface"""
        self.frame = ttk.Frame(self.root, padding=MAIN_PADDING)
        
        # Header
        self.create_header(self.frame, "Add Account Wizard", "Follow the steps to add a new RuneLite account")
        
        
        # Progress indicator
        self._create_progress_indicator()
        
        # Main content area
        self.content_frame = ttk.Frame(self.frame)
        self.content_frame.pack(fill=tk.BOTH, expand=True, pady=(20, 0))
        
        # Navigation buttons
        self._create_navigation_buttons()
        
        # Start with first step
        self._show_step(0)
        
    def _create_progress_indicator(self):
        """Create progress indicator for wizard steps"""
        progress_frame = ttk.Frame(self.frame)
        progress_frame.pack(fill=tk.X, pady=(0, 20))
        
        # Step indicators
        steps = ["Configure RuneLite", "Launch with Jagex", "Extract Credentials", "Save Account"]
        
        self.step_frames = []
        for i, step_name in enumerate(steps):
            step_frame = ttk.Frame(progress_frame)
            step_frame.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=2)
            
            # Step number circle
            step_label = ttk.Label(step_frame, text=str(i + 1), 
                                  style='Secondary.TButton', width=3, anchor='center')
            step_label.pack(pady=(0, 5))
            
            # Step name
            name_label = ttk.Label(step_frame, text=step_name, font=('Segoe UI', 8), anchor='center')
            name_label.pack()
            
            self.step_frames.append((step_label, name_label))
        
        self._update_progress_indicator()
    
    def _update_progress_indicator(self):
        """Update the progress indicator to show current step"""
        for i, (step_label, name_label) in enumerate(self.step_frames):
            if i == self.current_step:
                step_label.configure(style='Primary.TButton')
                name_label.configure(foreground='#DC8A00')  # Brand orange
            elif i < self.current_step:
                step_label.configure(style='Secondary.TButton')  
                name_label.configure(foreground='#2E8B57')  # Darker green (Sea Green)
            else:
                step_label.configure(style='Secondary.TButton')
                name_label.configure(foreground='#A5A5A5')  # Gray for pending
    
    def _create_navigation_buttons(self):
        """Create navigation buttons for wizard"""
        nav_frame = ttk.Frame(self.frame)
        nav_frame.pack(side=tk.BOTTOM, fill=tk.X, pady=(20, 0))
        
        self.back_btn = ttk.Button(nav_frame, text="← Back", 
                                  style='Secondary.TButton', 
                                  command=self._previous_step)
        self.back_btn.pack(side=tk.LEFT)
        
        self.next_btn = ttk.Button(nav_frame, text="Next →", 
                                  style='Primary.TButton', 
                                  command=self._next_step)
        self.next_btn.pack(side=tk.RIGHT)
        
        self.cancel_btn = ttk.Button(nav_frame, text="Cancel Add Account", 
                                    style='Secondary.TButton',
                                    command=self._cancel_wizard)
        self.cancel_btn.pack(side=tk.RIGHT, padx=(0, 10))
    
    def _show_step(self, step_number):
        """Show a specific wizard step"""
        # Clear current content
        for widget in self.content_frame.winfo_children():
            widget.destroy()
        
        self.current_step = step_number
        self._update_progress_indicator()
        self._update_navigation_buttons()
        
        # Show appropriate step content
        if step_number == 0:
            self._show_configure_step()
        elif step_number == 1:
            self._show_launch_step()
        elif step_number == 2:
            self._show_extract_step()
        elif step_number == 3:
            self._show_save_step()
    
    def _show_configure_step(self):
        """Step 1: Configure RuneLite"""
        step_frame = ttk.LabelFrame(self.content_frame, text="Step 1: Configure RuneLite", padding="15")
        step_frame.pack(fill=tk.BOTH, expand=True)
        
        instructions = '''To add a new account, you need to configure RuneLite to extract credentials:

1. Open RuneLite launcher
2. Go to Settings → Configure (or run "RuneLite (configure)" from Start Menu)
3. In the "Client arguments" box, add:
   --insecure-write-credentials
4. Click "Save"

⚠️  Security Note: This flag temporarily enables credential extraction for development.
    Remove it after adding your accounts for better security.'''
        
        text_widget = tk.Text(step_frame, wrap=tk.WORD, height=10, 
                             font=('Segoe UI', 10), bg='#2E2E2E', fg='#C6C6C6',
                             relief='flat', padx=10, pady=10)
        text_widget.pack(fill=tk.BOTH, expand=True)
        text_widget.insert('1.0', instructions)
        text_widget.configure(state='disabled')
        
        # Add helpful image placeholder
        help_frame = ttk.Frame(step_frame)
        help_frame.pack(fill=tk.X, pady=(10, 0))
        
        help_label = ttk.Label(help_frame, 
                              text="💡 Tip: The configure option is usually in your RuneLite launcher settings",
                              style='Placeholder.TLabel')
        help_label.pack()
    
    def _show_launch_step(self):
        """Step 2: Launch with Jagex"""
        step_frame = ttk.LabelFrame(self.content_frame, text="Step 2: Launch via Jagex Launcher", padding="15")
        step_frame.pack(fill=tk.BOTH, expand=True)
        
        instructions = '''Now launch RuneLite through the official Jagex Launcher:

1. Open the Jagex Launcher (NOT RuneLite directly)
2. Select "Old School RuneScape"
3. Make sure your desired account is selected
4. Click "Play" to launch the game

This will generate the credential files that we can import.

⚠️  Important: You must launch through the Jagex Launcher, not RuneLite directly,
    for the credential extraction to work properly.'''
        
        text_widget = tk.Text(step_frame, wrap=tk.WORD, height=8, 
                             font=('Segoe UI', 10), bg='#2E2E2E', fg='#C6C6C6',
                             relief='flat', padx=10, pady=10)
        text_widget.pack(fill=tk.BOTH, expand=True)
        text_widget.insert('1.0', instructions)
        text_widget.configure(state='disabled')
        
        # Status indicator
        self.launch_status = ttk.Label(step_frame, text="Waiting for you to launch via Jagex Launcher...",
                                      style='Placeholder.TLabel')
        self.launch_status.pack(pady=(10, 0))
    
    def _show_extract_step(self):
        """Step 3: Extract Credentials"""
        step_frame = ttk.LabelFrame(self.content_frame, text="Step 3: Extract Credentials", padding="15")
        step_frame.pack(fill=tk.BOTH, expand=True)
        
        instructions = '''Now we'll search for your RuneLite credentials file:

After launching RuneLite through the Jagex Launcher, a credentials file is created 
containing your account information.

We'll search in: C:/Users/{}/runelite/credentials'''.format(os.getenv("USERNAME", "YourUsername"))
        
        text_widget = tk.Text(step_frame, wrap=tk.WORD, height=6, 
                             font=('Segoe UI', 10), bg='#2E2E2E', fg='#C6C6C6',
                             relief='flat', padx=10, pady=10)
        text_widget.pack(fill=tk.BOTH, expand=True)
        text_widget.insert('1.0', instructions)
        text_widget.configure(state='disabled')
        
        # Status
        status_frame = ttk.Frame(step_frame)
        status_frame.pack(fill=tk.X, pady=(10, 0))
        
        self.extract_status = ttk.Label(status_frame, text="Click 'Search for Credentials' to begin...",
                                       style='Placeholder.TLabel')
        self.extract_status.pack()
        
        # Search button
        button_frame = ttk.Frame(step_frame)
        button_frame.pack(fill=tk.X, pady=(10, 0))
        
        self.search_btn = ttk.Button(button_frame, text="Search for Credentials",
                                    style='Primary.TButton',
                                    command=self._search_credentials)
        self.search_btn.pack()
        
        # Store extracted credentials
        self.extracted_credentials = None
    
    def _show_save_step(self):
        """Step 4: Save Account"""
        step_frame = ttk.LabelFrame(self.content_frame, text="Step 4: Save Account", padding="15")
        step_frame.pack(fill=tk.BOTH, expand=True)
        
        if hasattr(self, 'extracted_credentials') and self.extracted_credentials:
            creds = self.extracted_credentials
            
            # Show extracted information
            display_name = creds.get('JX_DISPLAY_NAME', 'Unknown')
            info_text = f'''Successfully found account credentials!

Account Name: {display_name}

Would you like to add an alias (description) for this account?
This is optional and helps you identify the account.'''
            
            info_label = ttk.Label(step_frame, text=info_text, style='Placeholder.TLabel', justify=tk.LEFT)
            info_label.pack(anchor=tk.W, pady=(0, 15))
            
            # Alias input
            alias_frame = ttk.Frame(step_frame)
            alias_frame.pack(fill=tk.X, pady=(0, 15))
            
            ttk.Label(alias_frame, text="Alias (Optional):", style='Subtitle.TLabel').pack(anchor=tk.W)
            self.alias_var = tk.StringVar(value="")
            self.alias_entry = ttk.Entry(alias_frame, textvariable=self.alias_var, font=('Segoe UI', 11))
            self.alias_entry.pack(fill=tk.X, pady=(5, 0))
            
            # Save button
            save_btn = ttk.Button(step_frame, text="Save Account", 
                                 style='Primary.TButton',
                                 command=self._save_account)
            save_btn.pack(pady=(15, 0))
            
        else:
            error_label = ttk.Label(step_frame, text="No credentials were extracted. Please go back and try again.",
                                   style='Placeholder.TLabel')
            error_label.pack(expand=True)
    
    def _search_credentials(self):
        """Search for existing credentials file"""
        self.extract_status.configure(text="Searching for credentials file...")
        self.search_btn.configure(state='disabled')
        
        try:
            # Search for existing credentials
            credentials = self.credential_service.find_existing_credentials()
            
            if credentials:
                # Get the display name
                display_name = self.credential_service.get_account_display_name(credentials)
                
                if display_name:
                    # Ask user to confirm this is the account they want to add
                    if messagebox.askyesno(
                        "Confirm Account", 
                        f"Found account: '{display_name}'\n\n"
                        f"Is this the account you want to add to EZLaunch?",
                        icon='question'
                    ):
                        self.extracted_credentials = credentials
                        self._on_credentials_extracted()
                    else:
                        self.extract_status.configure(text="Account not added. Click 'Search for Credentials' to try again.")
                        self.search_btn.configure(state='normal')
                else:
                    self.extract_status.configure(text="❌ Found credentials but no display name. Please launch RuneLite again.")
                    self.search_btn.configure(state='normal')
            else:
                self.extract_status.configure(text="❌ No credentials found. Make sure you launched RuneLite via Jagex Launcher.")
                self.search_btn.configure(state='normal')
                
        except Exception as e:
            self.extract_status.configure(text=f"❌ Error searching for credentials: {str(e)}")
            self.search_btn.configure(state='normal')
    
    def _on_credentials_extracted(self):
        """Called when credentials are successfully found and confirmed"""
        display_name = self.credential_service.get_account_display_name(self.extracted_credentials)
        self.extract_status.configure(text=f"✅ Credentials found for '{display_name}'!")
        self.search_btn.configure(text="Credentials Found", state='disabled')
        
        # Enable next button
        self.next_btn.configure(state='normal')
    
    def _save_account(self):
        """Save the account to storage"""
        if not hasattr(self, 'extracted_credentials') or not self.extracted_credentials:
            messagebox.showerror("Error", "No credentials to save")
            return
        
        try:
            alias = self.alias_var.get().strip()
            display_name = self.extracted_credentials.get('JX_DISPLAY_NAME', 'Unknown Account')
            
            # Create account from extracted credentials
            account = Account.from_credentials_format(self.extracted_credentials, alias)
            
            # Save to storage
            if self.account_service.add_account(account):
                if alias:
                    messagebox.showinfo("Success", f"Account '{display_name}' added successfully with alias '{alias}'!")
                else:
                    messagebox.showinfo("Success", f"Account '{display_name}' added successfully!")
                # Go back to account manager
                self.screen_manager.show_screen("account_manager")
            else:
                messagebox.showerror("Error", "Failed to save account. It may already exist.")
                
        except Exception as e:
            messagebox.showerror("Error", f"Failed to save account: {str(e)}")
    
    def _next_step(self):
        """Go to next wizard step"""
        if self.current_step < self.total_steps - 1:
            if self.current_step == 2:  # Extract step
                if not hasattr(self, 'extracted_credentials') or not self.extracted_credentials:
                    messagebox.showwarning("Not Ready", "Please extract credentials before continuing")
                    return
            
            self._show_step(self.current_step + 1)
    
    def _previous_step(self):
        """Go to previous wizard step"""
        if self.current_step > 0:
            self._show_step(self.current_step - 1)
    
    def _update_navigation_buttons(self):
        """Update navigation button states"""
        self.back_btn.configure(state='normal' if self.current_step > 0 else 'disabled')
        
        if self.current_step == self.total_steps - 1:  # Last step
            self.next_btn.configure(text="Finish", state='disabled')  # Save button handles completion
        elif self.current_step == 2:  # Extract step
            self.next_btn.configure(text="Next →", state='disabled')  # Enabled after extraction
        else:
            self.next_btn.configure(text="Next →", state='normal')
    
    def _cancel_wizard(self):
        """Cancel the wizard and return to account manager"""
        if messagebox.askyesno("Cancel", "Are you sure you want to cancel adding this account?"):
            self.screen_manager.show_screen("account_manager")