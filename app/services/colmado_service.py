from typing import Optional, Tuple, List
from app.database import get_supabase_client
from app.models import Colmado


class ColmadoService:
    """Service for handling colmado (store) operations"""
    
    def __init__(self):
        self.client = get_supabase_client()
    
    def create_colmado(
        self,
        seller_id: str,
        name: str,
        address: str,
        phone: str,
        description: Optional[str] = None
    ) -> Tuple[bool, Optional[str], Optional[Colmado]]:
        """
        Create a new colmado
        
        Args:
            seller_id: ID of the seller user
            name: Store name
            address: Store address
            phone: Contact phone
            description: Optional store description
        
        Returns:
            Tuple of (success, error_message, colmado)
        """
        try:
            # Create Colmado object for validation
            colmado = Colmado(
                seller_id=seller_id,
                name=name,
                address=address,
                phone=phone,
                description=description
            )
            
            # Validate data
            is_valid, error_message = colmado.validate()
            if not is_valid:
                return False, error_message, None
            
            # Insert into database
            response = self.client.table('colmados').insert({
                'seller_id': seller_id,
                'name': name,
                'address': address,
                'phone': phone,
                'description': description,
                'is_active': True
            }).execute()
            
            if not response.data:
                return False, "Failed to create store", None
            
            # Create Colmado object from response
            created_colmado = Colmado.from_dict(response.data[0])
            
            return True, None, created_colmado
            
        except Exception as e:
            error_message = str(e)
            
            # Handle common errors
            if "duplicate" in error_message.lower():
                return False, "A store with this name already exists", None
            else:
                return False, f"Failed to create store: {error_message}", None
    
    def get_colmado_by_seller(self, seller_id: str) -> Optional[Colmado]:
        """Get colmado by seller ID"""
        try:
            response = self.client.table('colmados').select('*').eq('seller_id', seller_id).execute()
            
            if response.data:
                return Colmado.from_dict(response.data[0])
            
            return None
            
        except Exception as e:
            print(f"Error getting colmado: {e}")
            return None
    
    def get_colmado_by_id(self, colmado_id: str) -> Optional[Colmado]:
        """Get colmado by ID"""
        try:
            response = self.client.table('colmados').select('*').eq('id', colmado_id).execute()
            
            if response.data:
                return Colmado.from_dict(response.data[0])
            
            return None
            
        except Exception as e:
            print(f"Error getting colmado: {e}")
            return None
    
    def update_colmado(
        self,
        colmado_id: str,
        name: Optional[str] = None,
        address: Optional[str] = None,
        phone: Optional[str] = None,
        description: Optional[str] = None,
        is_active: Optional[bool] = None
    ) -> Tuple[bool, Optional[str], Optional[Colmado]]:
        """Update colmado information"""
        try:
            update_data = {}
            
            if name is not None:
                update_data['name'] = name
            if address is not None:
                update_data['address'] = address
            if phone is not None:
                update_data['phone'] = phone
            if description is not None:
                update_data['description'] = description
            if is_active is not None:
                update_data['is_active'] = is_active
            
            if not update_data:
                return False, "No data to update", None
            
            response = self.client.table('colmados').update(update_data).eq('id', colmado_id).execute()
            
            if not response.data:
                return False, "Failed to update store", None
            
            updated_colmado = Colmado.from_dict(response.data[0])
            
            return True, None, updated_colmado
            
        except Exception as e:
            return False, f"Failed to update store: {str(e)}", None
    
    def get_all_active_colmados(self) -> List[Colmado]:
        """Get all active colmados"""
        try:
            response = self.client.table('colmados').select('*').eq('is_active', True).execute()
            
            return [Colmado.from_dict(data) for data in response.data]
            
        except Exception as e:
            print(f"Error getting colmados: {e}")
            return []