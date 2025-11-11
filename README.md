# 🛒 Mandadito - Seller Registration System

Sistema web de registro de vendedores (colmaderos) para la aplicación de delivery Mandadito.

## 📋 Características

- ✅ Registro de vendedores en 2 pasos
- ✅ Integración con Supabase Auth
- ✅ Gestión automática de roles
- ✅ Diseño responsivo con Tailwind CSS
- ✅ Validación de datos
- ✅ Interfaz moderna y amigable

## 🚀 Instalación Local

### Requisitos Previos

- Python 3.8 o superior
- Cuenta en Supabase
- pip (gestor de paquetes de Python)

### Pasos de Instalación

1. **Clonar el repositorio**
```bash
git clone <tu-repositorio>
cd mandadito_seller_registration
```

2. **Crear entorno virtual**
```bash
python -m venv venv

# En Windows
venv\Scripts\activate

# En Mac/Linux
source venv/bin/activate
```

3. **Instalar dependencias**
```bash
pip install -r requirements.txt
```

4. **Configurar variables de entorno**

Crea un archivo `.env` en la raíz del proyecto:

```env
SUPABASE_URL=tu_supabase_url
SUPABASE_KEY=tu_supabase_anon_key
SECRET_KEY=tu_secret_key_segura
FLASK_ENV=development
```

5. **Ejecutar la aplicación**
```bash
python run.py
```

La aplicación estará disponible en `http://localhost:5000`

## 📁 Estructura del Proyecto

```
mandadito_seller_registration/
│
├── app/
│   ├── __init__.py              # Inicialización de Flask
│   ├── config.py                # Configuración
│   ├── database.py              # Conexión Supabase
│   ├── models/                  # Modelos de datos
│   │   ├── user.py
│   │   └── colmado.py
│   ├── services/                # Lógica de negocio
│   │   ├── auth_service.py
│   │   └── colmado_service.py
│   └── routes/                  # Rutas/endpoints
│       └── seller_routes.py
│
├── templates/                   # Templates HTML
│   ├── base.html
│   ├── seller_registration.html
│   └── success.html
│
├── static/                      # Archivos estáticos
│   └── css/
│
├── .env                         # Variables de entorno
├── .gitignore                   # Archivos ignorados por Git
├── requirements.txt             # Dependencias Python
├── run.py                       # Punto de entrada
└── README.md                    # Este archivo
```

## 🔧 Configuración de Supabase

### 1. Ejecutar Scripts SQL

En el SQL Editor de Supabase, ejecuta los siguientes scripts:

**Script 1: Configuración base** (proporcionado por ti)
**Script 2: Tabla colmados** (ver documentación)

### 2. Obtener Credenciales

1. Ve a Settings → API
2. Copia:
   - Project URL
   - anon/public key

3. Agrégalas a tu archivo `.env`

## 🌐 Despliegue en Render

### Paso 1: Preparar el Proyecto

1. Asegúrate de tener un repositorio Git
2. Sube tu código a GitHub/GitLab

### Paso 2: Configurar Render

1. Ve a [Render.com](https://render.com)
2. Crea una cuenta o inicia sesión
3. Click en "New +" → "Web Service"
4. Conecta tu repositorio
5. Configura:
   - **Name**: mandadito-seller-registration
   - **Environment**: Python 3
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `gunicorn run:app`

### Paso 3: Variables de Entorno

En Render, agrega estas variables:

```
SUPABASE_URL=tu_supabase_url
SUPABASE_KEY=tu_supabase_key
SECRET_KEY=tu_secret_key_production
FLASK_ENV=production
```

### Paso 4: Deploy

Click en "Create Web Service" y espera el despliegue.

Tu app estará disponible en: `https://tu-app.onrender.com`

## 📱 Flujo de Registro

1. **Paso 1**: Usuario ingresa datos personales
   - Nombre completo
   - Email
   - Contraseña

2. **Paso 2**: Usuario registra su colmado
   - Nombre del colmado
   - Dirección
   - Teléfono
   - Descripción (opcional)

3. **Confirmación**: Mensaje de éxito con instrucciones

## 🔒 Seguridad

- ✅ Contraseñas hasheadas por Supabase
- ✅ Validación de datos en frontend y backend
- ✅ Row Level Security (RLS) en Supabase
- ✅ Variables de entorno para credenciales sensibles

## 🛠️ Tecnologías Utilizadas

- **Backend**: Flask (Python)
- **Base de Datos**: Supabase (PostgreSQL)
- **Frontend**: HTML + Tailwind CSS
- **Autenticación**: Supabase Auth
- **Hosting**: Render (recomendado)

## 📞 Soporte

Para problemas o preguntas:
- Email: soporte@mandadito.com
- Issues: [GitHub Issues](tu-repo/issues)

## 📄 Licencia

Este proyecto es privado y propiedad de Mandadito.

---

**Desarrollado con ❤️ para Mandadito**