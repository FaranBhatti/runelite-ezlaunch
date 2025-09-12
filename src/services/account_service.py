"""
Account storage and management service
"""

import json
import logging
import os
import base64
from pathlib import Path
from typing import List, Optional, Dict
from datetime import datetime
import shutil
from cryptography.fernet import Fernet
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC

from ..models.account import Account

class AccountService:
    """Service for managing account storage and operations"""
    
    def __init__(self):
        self.runelite_dir = self._get_runelite_directory()
        self.accounts_file = self.runelite_dir / "RuneLiteEzLaunchData"
        self.logger = logging.getLogger(__name__)
        
        # Initialize encryption
        self.fernet = self._get_encryption_key()
        
        # Ensure directories exist
        self._ensure_directories()
    
    def _get_runelite_directory(self) -> Path:
        """Get the RuneLite directory"""
        # Check for Windows path first, then fall back to default
        windows_path = Path("C:/Users") / os.getenv("USERNAME", "") / ".runelite"
        if windows_path.exists():
            return windows_path
        else:
            return Path.home() / ".runelite"
    
    def _get_encryption_key(self) -> Fernet:
        """Generate or load encryption key based on machine/user"""
        # Create a key based on username and home directory path for consistency
        username = os.getenv("USERNAME") or os.getenv("USER") or "default"
        home_path = os.path.expanduser("~")
        
        # Create deterministic key from username and home path
        # Using home path as a stable machine/user identifier
        password = f"{username}_{home_path}".encode('utf-8')
        salt = b"runelite_ezlaunch_salt_v1"  # Fixed salt for consistency
        
        kdf = PBKDF2HMAC(
            algorithm=hashes.SHA256(),
            length=32,
            salt=salt,
            iterations=100000,
        )
        key = base64.urlsafe_b64encode(kdf.derive(password))
        return Fernet(key)
    
    def _ensure_directories(self):
        """Create necessary directories if they don't exist"""
        try:
            self.runelite_dir.mkdir(parents=True, exist_ok=True)
            self.logger.info(f"Ensured RuneLite directory exists: {self.runelite_dir}")
        except Exception as e:
            self.logger.error(f"Error creating directories: {e}")
            raise
    
    def save_accounts(self, accounts: List[Account]) -> bool:
        """
        Save all accounts to encrypted storage
        
        Args:
            accounts: List of Account objects to save
            
        Returns:
            True if successful, False otherwise
        """
        try:
            # Convert accounts to serializable format
            accounts_data = {
                'version': '1.0',
                'last_updated': datetime.now().isoformat(),
                'accounts': [account.to_dict() for account in accounts]
            }
            
            # Convert to JSON string and encrypt
            json_str = json.dumps(accounts_data, ensure_ascii=False)
            encrypted_data = self.fernet.encrypt(json_str.encode('utf-8'))
            
            # Write encrypted data to temporary file first, then atomic rename
            temp_file = self.accounts_file.with_suffix('.tmp')
            with open(temp_file, 'wb') as f:
                f.write(encrypted_data)
            
            # Atomic rename
            temp_file.replace(self.accounts_file)
            
            self.logger.info(f"Successfully saved {len(accounts)} encrypted accounts")
            return True
            
        except Exception as e:
            self.logger.error(f"Error saving accounts: {e}")
            return False
    
    def load_accounts(self) -> List[Account]:
        """
        Load all accounts from encrypted storage
        
        Returns:
            List of Account objects
        """
        try:
            if not self.accounts_file.exists():
                self.logger.info("No accounts file found, returning empty list")
                return []
            
            # Read and decrypt data
            with open(self.accounts_file, 'rb') as f:
                encrypted_data = f.read()
            
            decrypted_data = self.fernet.decrypt(encrypted_data)
            accounts_data = json.loads(decrypted_data.decode('utf-8'))
            
            accounts = []
            for account_dict in accounts_data.get('accounts', []):
                try:
                    account = Account.from_dict(account_dict)
                    accounts.append(account)
                except Exception as e:
                    self.logger.warning(f"Error loading account {account_dict.get('account_id', 'unknown')}: {e}")
                    continue
            
            self.logger.info(f"Successfully loaded {len(accounts)} encrypted accounts")
            return accounts
            
        except Exception as e:
            self.logger.error(f"Error loading accounts (possibly corrupt or wrong key): {e}")
            return []
    
    def add_account(self, account: Account) -> bool:
        """
        Add a new account to storage
        
        Args:
            account: Account object to add
            
        Returns:
            True if successful, False otherwise
        """
        try:
            accounts = self.load_accounts()
            
            # Check for duplicate character IDs
            for existing in accounts:
                if existing.character_id == account.character_id:
                    self.logger.warning(f"Account with character ID {account.character_id} already exists")
                    return False
            
            accounts.append(account)
            return self.save_accounts(accounts)
            
        except Exception as e:
            self.logger.error(f"Error adding account: {e}")
            return False
    
    def remove_account(self, account_id: str) -> bool:
        """
        Remove an account from storage
        
        Args:
            account_id: ID of account to remove
            
        Returns:
            True if successful, False otherwise
        """
        try:
            accounts = self.load_accounts()
            original_count = len(accounts)
            
            accounts = [acc for acc in accounts if acc.account_id != account_id]
            
            if len(accounts) == original_count:
                self.logger.warning(f"Account {account_id} not found for removal")
                return False
            
            success = self.save_accounts(accounts)
            if success:
                self.logger.info(f"Successfully removed account {account_id}")
            
            return success
            
        except Exception as e:
            self.logger.error(f"Error removing account {account_id}: {e}")
            return False
    
    def update_account(self, account: Account) -> bool:
        """
        Update an existing account in storage
        
        Args:
            account: Account object with updated data
            
        Returns:
            True if successful, False otherwise
        """
        try:
            accounts = self.load_accounts()
            
            for i, existing in enumerate(accounts):
                if existing.account_id == account.account_id:
                    accounts[i] = account
                    success = self.save_accounts(accounts)
                    if success:
                        self.logger.info(f"Successfully updated account {account.account_id}")
                    return success
            
            self.logger.warning(f"Account {account.account_id} not found for update")
            return False
            
        except Exception as e:
            self.logger.error(f"Error updating account {account.account_id}: {e}")
            return False
    
    def get_account(self, account_id: str) -> Optional[Account]:
        """
        Get a specific account by ID
        
        Args:
            account_id: ID of account to retrieve
            
        Returns:
            Account object or None if not found
        """
        accounts = self.load_accounts()
        for account in accounts:
            if account.account_id == account_id:
                return account
        return None
    
    def get_accounts_by_display_name(self, display_name: str) -> List[Account]:
        """
        Get accounts matching a display name
        
        Args:
            display_name: Display name to search for
            
        Returns:
            List of matching Account objects
        """
        accounts = self.load_accounts()
        return [acc for acc in accounts if acc.display_name == display_name]
    
    def backup_accounts(self) -> bool:
        """
        Create a backup of the accounts file
        
        Returns:
            True if successful, False otherwise
        """
        try:
            if not self.accounts_file.exists():
                self.logger.info("No accounts file to backup")
                return True
            
            backup_name = f"RuneLiteEzLaunchData_backup_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
            backup_path = self.runelite_dir / backup_name
            
            shutil.copy2(self.accounts_file, backup_path)
            self.logger.info(f"Created backup: {backup_path}")
            return True
            
        except Exception as e:
            self.logger.error(f"Error creating backup: {e}")
            return False
    
    def get_storage_info(self) -> Dict[str, any]:
        """
        Get information about the storage system
        
        Returns:
            Dictionary with storage information
        """
        try:
            accounts = self.load_accounts()
            
            return {
                'runelite_dir': str(self.runelite_dir),
                'accounts_file': str(self.accounts_file),
                'accounts_count': len(accounts),
                'accounts_file_exists': self.accounts_file.exists(),
                'accounts_file_size': self.accounts_file.stat().st_size if self.accounts_file.exists() else 0,
                'last_modified': datetime.fromtimestamp(
                    self.accounts_file.stat().st_mtime
                ).isoformat() if self.accounts_file.exists() else None,
                'encrypted': True
            }
            
        except Exception as e:
            self.logger.error(f"Error getting storage info: {e}")
            return {'error': str(e)}