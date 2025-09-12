"""
Add Account Wizard - guided setup for adding new RuneLite accounts
"""

import tkinter as tk
from tkinter import ttk, messagebox
import threading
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
        self.monitoring = False
        self.monitor_thread = None
        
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
        
        instructions = '''We're now monitoring for the credentials file:

The wizard will automatically detect when RuneLite creates the credentials.properties file
and extract the account information.

File being monitored: ~/.runelite/credentials.properties'''
        
        text_widget = tk.Text(step_frame, wrap=tk.WORD, height=6, 
                             font=('Segoe UI', 10), bg='#2E2E2E', fg='#C6C6C6',
                             relief='flat', padx=10, pady=10)
        text_widget.pack(fill=tk.BOTH, expand=True)
        text_widget.insert('1.0', instructions)
        text_widget.configure(state='disabled')
        
        # Status and progress
        status_frame = ttk.Frame(step_frame)
        status_frame.pack(fill=tk.X, pady=(10, 0))
        
        self.extract_status = ttk.Label(status_frame, text="Click 'Start Monitoring' to begin...",
                                       style='Placeholder.TLabel')
        self.extract_status.pack()
        
        self.progress_bar = ttk.Progressbar(status_frame, mode='indeterminate')
        self.progress_bar.pack(fill=tk.X, pady=(10, 0))
        
        # Monitor button
        button_frame = ttk.Frame(step_frame)
        button_frame.pack(fill=tk.X, pady=(10, 0))
        
        self.monitor_btn = ttk.Button(button_frame, text="Start Monitoring",
                                     style='Primary.TButton',
                                     command=self._toggle_monitoring)
        self.monitor_btn.pack()
        
        # Store extracted credentials
        self.extracted_credentials = None
    
    def _show_save_step(self):
        """Step 4: Save Account"""
        step_frame = ttk.LabelFrame(self.content_frame, text="Step 4: Save Account", padding="15")
        step_frame.pack(fill=tk.BOTH, expand=True)
        
        if hasattr(self, 'extracted_credentials') and self.extracted_credentials:
            creds = self.extracted_credentials
            
            # Show extracted information
            info_text = f'''Successfully extracted account credentials!

Character ID: {creds.get('JX_CHARACTER_ID', 'Unknown')}
Display Name: {creds.get('JX_DISPLAY_NAME', 'Unknown')}
Session ID: {creds.get('JX_SESSION_ID', 'Unknown')[:20]}...

You can customize the display name for this account:'''
            
            info_label = ttk.Label(step_frame, text=info_text, style='Placeholder.TLabel', justify=tk.LEFT)
            info_label.pack(anchor=tk.W, pady=(0, 15))
            
            # Friendly name input
            name_frame = ttk.Frame(step_frame)
            name_frame.pack(fill=tk.X, pady=(0, 15))
            
            ttk.Label(name_frame, text="Account Name:", style='Subtitle.TLabel').pack(anchor=tk.W)
            self.friendly_name_var = tk.StringVar(value=creds.get('JX_DISPLAY_NAME', ''))
            self.friendly_name_entry = ttk.Entry(name_frame, textvariable=self.friendly_name_var, font=('Segoe UI', 11))
            self.friendly_name_entry.pack(fill=tk.X, pady=(5, 0))
            
            # Save button
            save_btn = ttk.Button(step_frame, text="Save Account", 
                                 style='Primary.TButton',
                                 command=self._save_account)
            save_btn.pack(pady=(15, 0))
            
        else:
            error_label = ttk.Label(step_frame, text="No credentials were extracted. Please go back and try again.",
                                   style='Placeholder.TLabel')
            error_label.pack(expand=True)
    
    def _toggle_monitoring(self):
        """Toggle monitoring on/off"""
        if self.monitoring:
            self._stop_monitoring()
        else:
            self._start_monitoring()
    
    def _start_monitoring(self):
        """Start monitoring for credentials file"""
        if self.monitoring:
            return
            
        self.monitoring = True
        self.monitor_btn.configure(text="Stop Monitoring", style='Danger.TButton')
        self.extract_status.configure(text="Monitoring for credentials file...")
        self.progress_bar.start()
        
        # Start monitoring in background thread
        self.monitor_thread = threading.Thread(target=self._monitor_credentials, daemon=True)
        self.monitor_thread.start()
    
    def _stop_monitoring(self):
        """Stop monitoring for credentials file"""
        if not self.monitoring:
            return
            
        self.monitoring = False
        self.monitor_btn.configure(text="Start Monitoring", style='Primary.TButton')
        self.extract_status.configure(text="Monitoring stopped. Click 'Start Monitoring' to try again.")
        self.progress_bar.stop()
    
    def _monitor_credentials(self):
        """Background thread to monitor credentials file"""
        def on_credentials_found(credentials):
            self.extracted_credentials = credentials
            # Update UI in main thread
            self.root.after(0, self._on_credentials_extracted)
        
        success = self.credential_service.monitor_credentials_file(on_credentials_found, timeout=60.0)
        
        if not success and self.monitoring:
            # Timeout occurred
            self.root.after(0, self._on_monitoring_timeout)
    
    def _on_credentials_extracted(self):
        """Called when credentials are successfully extracted"""
        self.monitoring = False
        self.progress_bar.stop()
        self.extract_status.configure(text="✅ Credentials extracted successfully!")
        self.monitor_btn.configure(text="Credentials Found", state='disabled')
        
        # Enable next button
        self.next_btn.configure(state='normal')
    
    def _on_monitoring_timeout(self):
        """Called when monitoring times out"""
        self.monitoring = False
        self.progress_bar.stop()
        self.extract_status.configure(text="⏰ Monitoring timed out. Try launching RuneLite again or click 'Start Monitoring'.")
        self.monitor_btn.configure(text="Start Monitoring", style='Primary.TButton')
    
    def _save_account(self):
        """Save the account to storage"""
        if not hasattr(self, 'extracted_credentials') or not self.extracted_credentials:
            messagebox.showerror("Error", "No credentials to save")
            return
        
        try:
            friendly_name = self.friendly_name_var.get().strip()
            if not friendly_name:
                messagebox.showerror("Error", "Please enter an account name")
                return
            
            # Create account from extracted credentials
            account = Account.from_credentials_format(self.extracted_credentials, friendly_name)
            
            # Save to storage
            if self.account_service.add_account(account):
                messagebox.showinfo("Success", f"Account '{friendly_name}' added successfully!")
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
            
            # Stop monitoring when leaving extract step
            if self.current_step == 2 and self.monitoring:
                self._stop_monitoring()
            
            self._show_step(self.current_step + 1)
    
    def _previous_step(self):
        """Go to previous wizard step"""
        if self.current_step > 0:
            # Stop monitoring when leaving extract step
            if self.current_step == 2 and self.monitoring:
                self._stop_monitoring()
            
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
            # Stop monitoring if active
            if self.monitoring:
                self._stop_monitoring()
            
            self.screen_manager.show_screen("account_manager")