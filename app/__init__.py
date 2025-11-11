from flask import Flask
from app.config import get_config
from app.routes import seller_bp


def create_app():
    """Application factory pattern"""
    
    # Create Flask app
    app = Flask(__name__, 
                template_folder='../templates',
                static_folder='../static')
    
    # Load configuration
    config = get_config()
    app.config.from_object(config)
    
    # Validate configuration
    try:
        config.validate()
    except ValueError as e:
        print(f"Configuration error: {e}")
        raise
    
    # Register blueprints
    app.register_blueprint(seller_bp)
    
    # Index route
    @app.route('/')
    def index():
        return '''
        <!DOCTYPE html>
        <html lang="es">
            <head>
                <meta charset="UTF-8">
                <meta name="viewport" content="width=device-width, initial-scale=1.0">
                <title>Mandadito - Seller Registration</title>
                <link rel="icon" href="{{ url_for('../static', filename='images/logo.png') }}">
                <script src="https://cdn.tailwindcss.com"></script>
                <script>
                    tailwind.config = {
                        theme: {
                            extend: {
                                colors: {
                                    // Colores Unificados con el Tema de Kotlin
                                    primary: '#1C49C0',
                                    primaryLight: '#4A6FD9',
                                    secondary: '#5558A3',
                                }
                            }
                        }
                    }
                </script>
                <style>
                    @keyframes fadeIn {
                        from { opacity: 0; transform: translateY(20px); }
                        to { opacity: 1; transform: translateY(0); }
                    }
                    .animate-fade-in {
                        animation: fadeIn 0.6s ease-out;
                    }
                    body {
                        /* Fondo más sutil usando los colores claros de tu tema (Background/Surface) */
                        background: linear-gradient(135deg, #F0F4FF 0%, #E8EEFF 100%);
                    }
                    .glass-effect {
                        /* La transparencia se mantiene para el efecto "vidrio" */
                        background: rgba(255, 255, 255, 0.95);
                        backdrop-filter: blur(10px);
                    }
                </style>
            </head>
            <body class="min-h-screen flex items-center justify-center p-4">
                <div class="glass-effect rounded-3xl shadow-2xl overflow-hidden animate-fade-in max-w-md w-full">
                    <div class="bg-gradient-to-br from-primary via-primaryLight to-secondary p-8 text-white text-center relative overflow-hidden">
                        <div class="absolute inset-0 opacity-10">
                            <div class="absolute top-0 right-0 w-48 h-48 bg-white rounded-full -mr-24 -mt-24"></div>
                            <div class="absolute bottom-0 left-0 w-32 h-32 bg-white rounded-full -ml-16 -mb-16"></div>
                        </div>
                        <div class="relative z-10">
                            <h1 class="text-3xl font-bold mb-2">Mandadito</h1>
                            <p class="text-sm opacity-95">Sistema de Registro de Vendedores</p>
                        </div>
                    </div>
                    <div class="p-10 text-center">
                        <p class="text-gray-600 mb-6">Únete a nuestra red de colmados y comienza a vender</p>
                        <a href="/seller/register" 
                           class="inline-block w-full bg-gradient-to-r from-primary to-primaryLight hover:from-[#0D2F8F] hover:to-primary text-white font-semibold py-4 px-8 rounded-xl transition-all transform hover:scale-[1.02] shadow-lg hover:shadow-xl">
                            Registrar mi Colmado
                        </a>
                        <p class="text-xs text-gray-500 mt-6">
                            ¿Ya tienes cuenta? Descarga la app móvil para iniciar sesión
                        </p>
                    </div>
                </div>
            </body>
        </html>
        '''
    
    return app