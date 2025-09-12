"""
Credential file handling service for RuneLite integration
"""

import os
import tempfile
from pathlib import Path
from typing import Dict, Optional
from datetime import datetime
import logging

class CredentialService:
    """Service for handling RuneLite credential files"""
    
    def __init__(self):
        # Check for Windows path first, then fall back to default
        windows_path = Path("C:/Users") / os.getenv("USERNAME", "") / ".runelite"
        if windows_path.exists():
            self.runelite_dir = windows_path
        else:
            self.runelite_dir = Path.home() / ".runelite"
        
        self.credentials_file = self.runelite_dir / "credentials"  # Changed from credentials.properties
        self.logger = logging.getLogger(__name__)
    
    def read_credentials_file(self, file_path: Optional[Path] = None) -> Optional[Dict[str, str]]:
        """
        Read and parse RuneLite credentials.properties file
        
        Args:
            file_path: Optional path to credentials file, defaults to RuneLite default
            
        Returns:
            Dictionary of credential key-value pairs or None if file doesn't exist
        """
        if file_path is None:
            file_path = self.credentials_file
            
        try:
            if not file_path.exists():
                self.logger.warning(f"Credentials file not found: {file_path}")
                return None
                
            credentials = {}
            with open(file_path, 'r', encoding='utf-8') as f:
                for line in f:
                    line = line.strip()
                    # Skip comments and empty lines
                    if line.startswith('#') or not line:
                        continue
                    # Parse key=value pairs
                    if '=' in line:
                        key, value = line.split('=', 1)
                        credentials[key.strip()] = value.strip()
            
            self.logger.info(f"Successfully read {len(credentials)} credential entries")
            return credentials
            
        except Exception as e:
            self.logger.error(f"Error reading credentials file {file_path}: {e}")
            return None
    
    def write_credentials_file(self, credentials: Dict[str, str], file_path: Optional[Path] = None) -> bool:
        """
        Write credentials to a properties file in RuneLite format
        
        Args:
            credentials: Dictionary of credential key-value pairs
            file_path: Optional path to write to, defaults to temporary file
            
        Returns:
            True if successful, False otherwise
        """
        if file_path is None:
            # Create a temporary file for session launching
            temp_fd, temp_path = tempfile.mkstemp(suffix='.properties', prefix='runelite_session_')
            file_path = Path(temp_path)
            os.close(temp_fd)  # Close the file descriptor, we'll write with open()
        
        try:
            with open(file_path, 'w', encoding='utf-8') as f:
                # Write security warning header
                f.write("#Do not share this file with anyone\\n")
                f.write(f"#{datetime.now().strftime('%a %b %d %H:%M:%S %Z %Y')}\\n")
                
                # Write credential key-value pairs
                for key, value in credentials.items():
                    f.write(f"{key}={value}\\n")
            
            self.logger.info(f"Successfully wrote credentials to {file_path}")
            return True
            
        except Exception as e:
            self.logger.error(f"Error writing credentials file {file_path}: {e}")
            return False
    
    def create_temporary_credentials_file(self, credentials: Dict[str, str]) -> Optional[Path]:
        """
        Create a temporary credentials file for launching RuneLite
        
        Args:
            credentials: Dictionary of credential key-value pairs
            
        Returns:
            Path to temporary file or None if creation failed
        """
        try:
            temp_fd, temp_path = tempfile.mkstemp(
                suffix='.properties', 
                prefix='runelite_ezlaunch_',
                dir=tempfile.gettempdir()
            )
            temp_file = Path(temp_path)
            os.close(temp_fd)
            
            if self.write_credentials_file(credentials, temp_file):
                self.logger.info(f"Created temporary credentials file: {temp_file}")
                return temp_file
            else:
                # Clean up failed file
                temp_file.unlink(missing_ok=True)
                return None
                
        except Exception as e:
            self.logger.error(f"Error creating temporary credentials file: {e}")
            return None
    
    def cleanup_temporary_file(self, file_path: Path) -> bool:
        """
        Safely delete a temporary credentials file
        
        Args:
            file_path: Path to temporary file to delete
            
        Returns:
            True if successful, False otherwise
        """
        try:
            if file_path.exists():
                file_path.unlink()
                self.logger.info(f"Cleaned up temporary file: {file_path}")
            return True
        except Exception as e:
            self.logger.error(f"Error cleaning up temporary file {file_path}: {e}")
            return False
    
    def validate_credentials(self, credentials: Dict[str, str]) -> bool:
        """
        Validate that credentials contain required fields
        
        Args:
            credentials: Dictionary of credential key-value pairs
            
        Returns:
            True if credentials are valid, False otherwise
        """
        required_fields = ['JX_CHARACTER_ID', 'JX_SESSION_ID', 'JX_DISPLAY_NAME']
        
        for field in required_fields:
            if field not in credentials or not credentials[field].strip():
                self.logger.warning(f"Missing or empty required field: {field}")
                return False
        
        return True
    
    def monitor_credentials_file(self, callback, timeout: float = 30.0) -> bool:
        """
        Monitor the RuneLite credentials file for changes (for guided setup)
        
        Args:
            callback: Function to call when credentials are detected
            timeout: Maximum time to wait in seconds
            
        Returns:
            True if credentials were detected, False if timeout
        """
        import time
        start_time = time.time()
        last_mtime = None
        
        if self.credentials_file.exists():
            last_mtime = self.credentials_file.stat().st_mtime
        
        while time.time() - start_time < timeout:
            try:
                if self.credentials_file.exists():
                    current_mtime = self.credentials_file.stat().st_mtime
                    
                    # File was created or modified
                    if last_mtime is None or current_mtime > last_mtime:
                        credentials = self.read_credentials_file()
                        if credentials and self.validate_credentials(credentials):
                            callback(credentials)
                            return True
                        last_mtime = current_mtime
                
                time.sleep(0.5)  # Check every 500ms
                
            except Exception as e:
                self.logger.error(f"Error monitoring credentials file: {e}")
                time.sleep(1.0)
        
        return False
    
    def find_existing_credentials(self) -> Optional[Dict[str, str]]:
        """
        Search for existing RuneLite credentials file
        
        Returns:
            Dictionary of credential key-value pairs or None if not found
        """
        # Try the credentials file (no extension)
        if self.credentials_file.exists():
            credentials = self.read_credentials_file(self.credentials_file)
            if credentials and self.validate_credentials(credentials):
                return credentials
        
        # Try with .properties extension as fallback
        properties_file = self.runelite_dir / "credentials.properties"
        if properties_file.exists():
            credentials = self.read_credentials_file(properties_file)
            if credentials and self.validate_credentials(credentials):
                return credentials
        
        return None
    
    def get_account_display_name(self, credentials: Dict[str, str]) -> Optional[str]:
        """
        Extract the display name from credentials
        
        Args:
            credentials: Dictionary of credential key-value pairs
            
        Returns:
            Display name or None if not found
        """
        return credentials.get('JX_DISPLAY_NAME')