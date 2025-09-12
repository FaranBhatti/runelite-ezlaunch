"""
RuneLite launcher service for launching RuneLite with specific credentials
"""

import os
import subprocess
import platform
import logging
import time
import threading
from pathlib import Path
from typing import Optional, List
import tempfile

from .credential_service import CredentialService
from ..models.account import Account


class LauncherService:
    """Service for launching RuneLite with specific account credentials"""
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self.credential_service = CredentialService()
        self.platform = platform.system().lower()
        
    def find_runelite_executable(self) -> Optional[Path]:
        """
        Find the RuneLite executable on the system
        
        Returns:
            Path to RuneLite executable or None if not found
        """
        possible_paths = []
        
        if self.platform == "windows":
            # Common Windows installation paths
            possible_paths.extend([
                Path.home() / "AppData" / "Local" / "RuneLite" / "RuneLite.exe",
                Path("C:/Users") / os.getenv("USERNAME", "") / "AppData" / "Local" / "RuneLite" / "RuneLite.exe",
                Path("C:/Program Files/RuneLite/RuneLite.exe"),
                Path("C:/Program Files (x86)/RuneLite/RuneLite.exe"),
            ])
        elif self.platform == "darwin":  # macOS
            # Common macOS installation paths
            possible_paths.extend([
                Path("/Applications/RuneLite.app/Contents/MacOS/RuneLite"),
                Path.home() / "Applications" / "RuneLite.app" / "Contents" / "MacOS" / "RuneLite",
            ])
        else:  # Linux
            # Common Linux installation paths
            possible_paths.extend([
                Path.home() / ".local" / "share" / "RuneLite" / "RuneLite",
                Path("/usr/local/bin/RuneLite"),
                Path("/usr/bin/RuneLite"),
                Path.home() / "RuneLite" / "RuneLite",
            ])
        
        # Check each possible path
        for path in possible_paths:
            if path.exists():
                self.logger.info(f"Found RuneLite executable at: {path}")
                return path
        
        # Try to find via which/where command
        try:
            if self.platform == "windows":
                result = subprocess.run(["where", "RuneLite"], 
                                      capture_output=True, text=True, check=True)
            else:
                result = subprocess.run(["which", "RuneLite"], 
                                      capture_output=True, text=True, check=True)
            
            if result.stdout.strip():
                path = Path(result.stdout.strip())
                self.logger.info(f"Found RuneLite executable via command: {path}")
                return path
                
        except subprocess.CalledProcessError:
            pass
        
        self.logger.warning("RuneLite executable not found")
        return None
    
    def launch_runelite(self, account: Account, runelite_path: Optional[Path] = None) -> bool:
        """
        Launch RuneLite with the specified account credentials
        
        Args:
            account: Account object containing credentials to use
            runelite_path: Optional path to RuneLite executable
            
        Returns:
            True if launch was successful, False otherwise
        """
        try:
            # Find RuneLite executable if not provided
            if runelite_path is None:
                runelite_path = self.find_runelite_executable()
                
            if runelite_path is None:
                self.logger.error("RuneLite executable not found")
                return False
            
            # Get RuneLite directory and backup existing credentials
            runelite_dir = self.credential_service.runelite_dir
            credentials_file = runelite_dir / "credentials.properties"
            backup_file = None
            
            # Backup existing credentials if they exist
            if credentials_file.exists():
                backup_file = runelite_dir / f"credentials.properties.backup.{int(time.time())}"
                credentials_file.rename(backup_file)
                self.logger.info(f"Backed up existing credentials to: {backup_file}")
            
            # Write new credentials file
            credentials = account.to_credentials_format()
            if not self.credential_service.write_credentials_file(credentials, credentials_file):
                self.logger.error("Failed to write credentials file")
                # Restore backup if write failed
                if backup_file and backup_file.exists():
                    backup_file.rename(credentials_file)
                return False
            
            # Build launch command (just the executable, no special parameters needed)
            launch_cmd = [str(runelite_path)]
            
            # Launch RuneLite
            self.logger.info(f"Launching RuneLite with account: {account.display_name}")
            self.logger.info(f"Launch command: {' '.join(launch_cmd)}")
            
            # For debugging, capture output temporarily
            process = subprocess.Popen(
                launch_cmd,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                start_new_session=True,  # Detach from parent process
                text=True
            )
            
            # Give RuneLite a moment to start and read the credentials
            time.sleep(2)
            
            # Clean up: restore original credentials after a delay
            if backup_file and backup_file.exists():
                # Schedule restoration of original credentials after 5 seconds
                def restore_credentials():
                    try:
                        time.sleep(5)
                        if credentials_file.exists():
                            credentials_file.unlink()
                        backup_file.rename(credentials_file)
                        self.logger.info("Restored original credentials")
                    except Exception as e:
                        self.logger.warning(f"Failed to restore credentials: {e}")
                
                threading.Thread(target=restore_credentials, daemon=True).start()
            
            # Update account last used timestamp
            account.update_last_used()
            
            self.logger.info(f"RuneLite launched successfully with PID: {process.pid}")
            return True
            
        except Exception as e:
            self.logger.error(f"Error launching RuneLite: {e}")
            return False
    
    def _build_launch_command(self, runelite_path: Path, credentials_file: Path) -> List[str]:
        """
        Build the command to launch RuneLite with credentials
        
        Args:
            runelite_path: Path to RuneLite executable
            credentials_file: Path to temporary credentials file
            
        Returns:
            List of command arguments
        """
        cmd = [str(runelite_path)]
        
        # Add credentials file parameter
        # RuneLite uses --config-dir or -c to specify config directory
        # We'll pass the credentials file directory
        config_dir = credentials_file.parent
        cmd.extend(["--config-dir", str(config_dir)])
        
        # Rename the credentials file to just "credentials" in the temp directory
        # This is what RuneLite expects to find
        expected_credentials_path = config_dir / "credentials"
        if expected_credentials_path != credentials_file:
            try:
                credentials_file.rename(expected_credentials_path)
                self.logger.info(f"Renamed credentials file to: {expected_credentials_path}")
            except Exception as e:
                self.logger.warning(f"Could not rename credentials file: {e}")
        
        return cmd
    
    def launch_runelite_with_manual_path(self, account: Account, executable_path: str) -> bool:
        """
        Launch RuneLite with a manually specified executable path
        
        Args:
            account: Account object containing credentials to use
            executable_path: User-provided path to RuneLite executable
            
        Returns:
            True if launch was successful, False otherwise
        """
        try:
            path = Path(executable_path)
            if not path.exists():
                self.logger.error(f"RuneLite executable not found at: {path}")
                return False
            
            return self.launch_runelite(account, path)
            
        except Exception as e:
            self.logger.error(f"Error launching RuneLite with manual path: {e}")
            return False
    
    def validate_runelite_executable(self, path: Path) -> bool:
        """
        Validate that a given path is a valid RuneLite executable
        
        Args:
            path: Path to validate
            
        Returns:
            True if valid, False otherwise
        """
        try:
            if not path.exists():
                return False
            
            # Check if it's executable (on Unix systems)
            if self.platform != "windows" and not os.access(path, os.X_OK):
                return False
            
            # Try to run with --help to see if it's RuneLite
            result = subprocess.run([str(path), "--help"], 
                                  capture_output=True, text=True, timeout=10)
            
            # Check if output contains RuneLite-specific text
            output = result.stdout.lower() + result.stderr.lower()
            return "runelite" in output or "oldschool" in output
            
        except (subprocess.TimeoutExpired, subprocess.CalledProcessError, Exception):
            return False
    
    def cleanup_temp_files(self):
        """Clean up any temporary credentials files"""
        try:
            temp_dir = Path(tempfile.gettempdir())
            for temp_file in temp_dir.glob("runelite_ezlaunch_*"):
                try:
                    temp_file.unlink()
                    self.logger.info(f"Cleaned up temporary file: {temp_file}")
                except Exception as e:
                    self.logger.warning(f"Could not clean up {temp_file}: {e}")
        except Exception as e:
            self.logger.error(f"Error cleaning up temporary files: {e}")