from supabase import create_client, Client
from app.config import get_config
import time


class Database:
    """Singleton database connection manager"""
    
    _instance = None
    _client: Client = None
    _initialized = False
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(Database, cls).__new__(cls)
        return cls._instance
    
    def _initialize(self):
        """Initialize Supabase client with retry logic"""
        if self._initialized and self._client is not None:
            return
            
        config = get_config()
        
        if not config.SUPABASE_URL or not config.SUPABASE_KEY:
            raise ValueError(
                "Supabase credentials not configured. "
                "Please create a .env file with SUPABASE_URL and SUPABASE_KEY. "
                "See .env.example for reference."
            )
        
        # Validate URL format
        if not config.SUPABASE_URL.startswith('http'):
            raise ValueError(
                f"Invalid SUPABASE_URL format: {config.SUPABASE_URL}. "
                "URL should start with https://"
            )
        
        # Retry logic for connection issues
        max_retries = 3
        retry_delay = 1
        
        for attempt in range(max_retries):
            try:
                self._client = create_client(
                    supabase_url=config.SUPABASE_URL,
                    supabase_key=config.SUPABASE_KEY
                )
                self._initialized = True
                return
            except Exception as e:
                error_msg = str(e)
                if "getaddrinfo failed" in error_msg or "11001" in error_msg:
                    if attempt < max_retries - 1:
                        # Wait before retrying
                        time.sleep(retry_delay * (attempt + 1))
                        continue
                    else:
                        raise ConnectionError(
                            f"Failed to connect to Supabase after {max_retries} attempts. "
                            f"Please check your SUPABASE_URL: {config.SUPABASE_URL}. "
                            f"Make sure it's correct and you have an internet connection. "
                            f"Original error: {error_msg}"
                        )
                raise
    
    @property
    def client(self) -> Client:
        """Get Supabase client instance"""
        if not self._initialized:
            self._initialize()
        if self._client is None:
            raise ValueError("Failed to initialize Supabase client")
        return self._client
    
    def get_client(self) -> Client:
        """Get Supabase client instance (alternative method)"""
        return self.client


# Global database instance (lazy initialization)
# The client will be created when first accessed, not at import time
db = Database()


def get_supabase_client() -> Client:
    """Helper function to get Supabase client"""
    return db.client