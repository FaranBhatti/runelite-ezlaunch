"""
Account data model for RuneLite EZLaunch
"""

from dataclasses import dataclass
from datetime import datetime
from typing import Optional
import uuid

@dataclass
class Account:
    """Represents a RuneLite account with credentials and metadata"""
    
    # Core credential fields (from RuneLite credentials.properties)
    character_id: str
    session_id: str
    display_name: str
    refresh_token: Optional[str] = None
    access_token: Optional[str] = None
    
    # Metadata fields for account management
    account_id: str = None
    friendly_name: Optional[str] = None  # User-customizable name
    created_at: Optional[datetime] = None
    last_used: Optional[datetime] = None
    is_active: bool = True
    
    def __post_init__(self):
        """Initialize computed fields after dataclass creation"""
        if self.account_id is None:
            self.account_id = str(uuid.uuid4())
        if self.created_at is None:
            self.created_at = datetime.now()
        if self.friendly_name is None:
            self.friendly_name = self.display_name
    
    @property
    def status(self) -> str:
        """Get account status for display"""
        if not self.is_active:
            return "Inactive"
        if self.session_id and self.character_id:
            return "Valid"
        return "Invalid"
    
    @property
    def last_used_display(self) -> str:
        """Get formatted last used time for display"""
        if self.last_used is None:
            return "Never"
        
        now = datetime.now()
        diff = now - self.last_used
        
        if diff.days > 0:
            return f"{diff.days} days ago"
        elif diff.seconds > 3600:
            hours = diff.seconds // 3600
            return f"{hours} hours ago"
        elif diff.seconds > 60:
            minutes = diff.seconds // 60
            return f"{minutes} minutes ago"
        else:
            return "Just now"
    
    def update_last_used(self):
        """Update the last used timestamp"""
        self.last_used = datetime.now()
    
    def to_credentials_format(self) -> dict:
        """Convert to RuneLite credentials.properties format"""
        return {
            'JX_CHARACTER_ID': self.character_id,
            'JX_SESSION_ID': self.session_id,
            'JX_DISPLAY_NAME': self.display_name,
            'JX_REFRESH_TOKEN': self.refresh_token or '',
            'JX_ACCESS_TOKEN': self.access_token or ''
        }
    
    @classmethod
    def from_credentials_format(cls, credentials: dict, friendly_name: Optional[str] = None):
        """Create Account from RuneLite credentials.properties format"""
        return cls(
            character_id=credentials.get('JX_CHARACTER_ID', ''),
            session_id=credentials.get('JX_SESSION_ID', ''),
            display_name=credentials.get('JX_DISPLAY_NAME', ''),
            refresh_token=credentials.get('JX_REFRESH_TOKEN') or None,
            access_token=credentials.get('JX_ACCESS_TOKEN') or None,
            friendly_name=friendly_name or credentials.get('JX_DISPLAY_NAME', '')
        )
    
    def to_dict(self) -> dict:
        """Convert to dictionary for serialization"""
        return {
            'account_id': self.account_id,
            'character_id': self.character_id,
            'session_id': self.session_id,
            'display_name': self.display_name,
            'refresh_token': self.refresh_token,
            'access_token': self.access_token,
            'friendly_name': self.friendly_name,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'last_used': self.last_used.isoformat() if self.last_used else None,
            'is_active': self.is_active
        }
    
    @classmethod
    def from_dict(cls, data: dict):
        """Create Account from dictionary (deserialization)"""
        return cls(
            account_id=data.get('account_id'),
            character_id=data.get('character_id', ''),
            session_id=data.get('session_id', ''),
            display_name=data.get('display_name', ''),
            refresh_token=data.get('refresh_token'),
            access_token=data.get('access_token'),
            friendly_name=data.get('friendly_name'),
            created_at=datetime.fromisoformat(data['created_at']) if data.get('created_at') else None,
            last_used=datetime.fromisoformat(data['last_used']) if data.get('last_used') else None,
            is_active=data.get('is_active', True)
        )
    
    def __str__(self) -> str:
        """String representation for debugging"""
        return f"Account(id={self.account_id[:8]}, name={self.friendly_name}, status={self.status})"