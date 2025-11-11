from dataclasses import dataclass
from typing import Optional
from datetime import datetime


@dataclass
class Colmado:
    """Colmado (Store) model"""
    
    id: Optional[str] = None
    seller_id: Optional[str] = None
    name: str = ""
    address: str = ""
    phone: str = ""
    description: Optional[str] = None
    is_active: bool = True
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None
    
    def to_dict(self) -> dict:
        """Convert colmado to dictionary"""
        return {
            'id': self.id,
            'seller_id': self.seller_id,
            'name': self.name,
            'address': self.address,
            'phone': self.phone,
            'description': self.description,
            'is_active': self.is_active,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'updated_at': self.updated_at.isoformat() if self.updated_at else None
        }
    
    @classmethod
    def from_dict(cls, data: dict) -> 'Colmado':
        """Create Colmado instance from dictionary"""
        return cls(
            id=data.get('id'),
            seller_id=data.get('seller_id'),
            name=data.get('name', ''),
            address=data.get('address', ''),
            phone=data.get('phone', ''),
            description=data.get('description'),
            is_active=data.get('is_active', True),
            created_at=data.get('created_at'),
            updated_at=data.get('updated_at')
        )
    
    def validate(self) -> tuple[bool, Optional[str]]:
        """Validate colmado data"""
        if not self.name or len(self.name.strip()) < 3:
            return False, "Store name must be at least 3 characters long"
        
        if not self.address or len(self.address.strip()) < 5:
            return False, "Address must be at least 5 characters long"
        
        if not self.phone or len(self.phone.strip()) < 10:
            return False, "Phone number must be at least 10 digits"
        
        if not self.seller_id:
            return False, "Seller ID is required"
        
        return True, None