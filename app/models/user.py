from dataclasses import dataclass
from typing import Optional
from datetime import datetime


@dataclass
class User:
    """User model representing a seller"""
    
    id: Optional[str] = None
    email: str = ""
    nombre: str = ""
    activo: bool = True
    created_at: Optional[datetime] = None
    
    def to_dict(self) -> dict:
        """Convert user to dictionary"""
        return {
            'id': self.id,
            'email': self.email,
            'nombre': self.nombre,
            'activo': self.activo,
            'created_at': self.created_at.isoformat() if self.created_at else None
        }
    
    @classmethod
    def from_dict(cls, data: dict) -> 'User':
        """Create User instance from dictionary"""
        return cls(
            id=data.get('id'),
            email=data.get('email', ''),
            nombre=data.get('nombre', ''),
            activo=data.get('activo', True),
            created_at=data.get('created_at')
        )
    
    def validate(self) -> tuple[bool, Optional[str]]:
        """Validate user data"""
        if not self.email or '@' not in self.email:
            return False, "Invalid email address"
        
        if not self.nombre or len(self.nombre.strip()) < 3:
            return False, "Name must be at least 3 characters long"
        
        return True, None