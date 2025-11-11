from typing import Optional, Tuple
from app.database import get_supabase_client
from app.models import User


class AuthService:
    """Service for handling authentication operations"""
    
    def __init__(self):
        self.client = get_supabase_client()
    
    def register_seller(
        self, 
        email: str, 
        password: str, 
        nombre: str
    ) -> Tuple[bool, Optional[str], Optional[User]]:
        """
        Register a new seller user
        
        Args:
            email: User email
            password: User password
            nombre: User full name
        
        Returns:
            Tuple of (success, error_message, user)
        """
        try:
            # Create user in Supabase Auth with seller role in metadata
            auth_response = self.client.auth.sign_up({
                "email": email,
                "password": password,
                "options": {
                    "data": {
                        "nombre": nombre,
                        "role": "seller"  # CRÍTICO: El trigger leerá esto
                    }
                }
            })
            
            if not auth_response.user:
                return False, "Failed to create user account", None
            
            user_id = auth_response.user.id
            
            # Wait for trigger to execute and assign seller role
            import time
            time.sleep(1)
            
            # Verify profile was created
            profile_response = self.client.table('profiles').select('*').eq('id', user_id).execute()
            
            if not profile_response.data:
                return False, "Profile creation failed", None
            
            # Verify seller role was assigned by trigger (solo verificación, no inserción)
            user_role_response = self.client.table('user_roles').select('role_id').eq('user_id', user_id).execute()
            
            if not user_role_response.data:
                return False, "Role assignment failed", None
            
            # Verificar que tiene el rol de seller (id=2)
            seller_role_response = self.client.table('roles').select('id').eq('name', 'seller').execute()
            if seller_role_response.data:
                seller_role_id = seller_role_response.data[0]['id']
                has_seller_role = any(role['role_id'] == seller_role_id for role in user_role_response.data)
                if not has_seller_role:
                    return False, "Seller role not assigned correctly", None
            
            # Create User object
            user = User(
                id=user_id,
                email=email,
                nombre=nombre,
                activo=True
            )
            
            return True, None, user
            
        except ConnectionError as e:
            # Handle connection errors
            error_message = str(e)
            if "getaddrinfo failed" in error_message or "11001" in error_message:
                return False, "No se puede conectar a la base de datos. Por favor verifica: 1) Que tu proyecto de Supabase esté activo (no pausado) en el dashboard, 2) Que la URL en el archivo .env sea correcta, 3) Tu conexión a internet. Ve a https://supabase.com/dashboard para verificar el estado de tu proyecto.", None
            return False, f"Error de conexión: {error_message}", None
        except ValueError as e:
            # Handle configuration errors
            error_message = str(e)
            if "not configured" in error_message.lower():
                return False, "Database not configured. Please contact the administrator.", None
            return False, f"Configuration error: {error_message}", None
        except Exception as e:
            error_message = str(e)
            
            # Handle common errors
            if "already registered" in error_message.lower() or "user already registered" in error_message.lower():
                return False, "This email is already registered", None
            elif "password" in error_message.lower() and ("weak" in error_message.lower() or "short" in error_message.lower()):
                return False, "Password must be at least 6 characters", None
            elif "getaddrinfo failed" in error_message or "11001" in error_message:
                return False, "No se puede conectar a la base de datos. El proyecto de Supabase podría estar pausado. Por favor: 1) Ve a https://supabase.com/dashboard, 2) Verifica que tu proyecto esté activo, 3) Si está pausado, haz clic en 'Resume', 4) Verifica que la URL en .env sea correcta.", None
            else:
                return False, f"Registration failed: {error_message}", None
    
    def get_user_by_id(self, user_id: str) -> Optional[User]:
        """Get user by ID"""
        try:
            response = self.client.table('profiles').select('*').eq('id', user_id).execute()
            
            if response.data:
                return User.from_dict(response.data[0])
            
            return None
            
        except Exception as e:
            print(f"Error getting user: {e}")
            return None
    
    def verify_seller_role(self, user_id: str) -> bool:
        """Verify if user has seller role"""
        try:
            response = self.client.table('user_roles').select('''
                user_id,
                roles:role_id (
                    name
                )
            ''').eq('user_id', user_id).execute()
            
            if response.data:
                for record in response.data:
                    if record.get('roles', {}).get('name') == 'seller':
                        return True
            
            return False
            
        except Exception as e:
            print(f"Error verifying seller role: {e}")
            return False