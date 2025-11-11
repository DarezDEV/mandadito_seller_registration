from flask import Blueprint, render_template, request, jsonify, session
from app.services import AuthService, ColmadoService

seller_bp = Blueprint('seller', __name__, url_prefix='/seller')


@seller_bp.route('/register', methods=['GET'])
def register_page():
    """Render seller registration page"""
    return render_template('seller_registration.html')


@seller_bp.route('/register/user', methods=['POST'])
def register_user():
    """
    Handle user registration (Step 1)
    Expected JSON: { "email": "...", "password": "...", "nombre": "..." }
    """
    try:
        data = request.get_json()
        
        # Validate input
        email = data.get('email', '').strip()
        password = data.get('password', '').strip()
        nombre = data.get('nombre', '').strip()
        
        if not all([email, password, nombre]):
            return jsonify({
                'success': False,
                'message': 'All fields are required'
            }), 400
        
        # Create user
        auth_service = AuthService()
        success, error_message, user = auth_service.register_seller(
            email=email,
            password=password,
            nombre=nombre
        )
        
        if not success:
            return jsonify({
                'success': False,
                'message': error_message
            }), 400
        
        # Store user ID in session for step 2
        session['temp_seller_id'] = user.id
        
        return jsonify({
            'success': True,
            'message': 'User registered successfully',
            'user_id': user.id
        }), 201
        
    except Exception as e:
        return jsonify({
            'success': False,
            'message': f'Server error: {str(e)}'
        }), 500


@seller_bp.route('/register/colmado', methods=['POST'])
def register_colmado():
    """
    Handle colmado registration (Step 2)
    Expected JSON: { "seller_id": "...", "name": "...", "address": "...", "phone": "...", "description": "..." }
    """
    try:
        data = request.get_json()
        
        # Get seller ID from request or session
        seller_id = data.get('seller_id') or session.get('temp_seller_id')
        
        if not seller_id:
            return jsonify({
                'success': False,
                'message': 'Seller ID not found. Please complete step 1 first.'
            }), 400
        
        # Validate input
        name = data.get('name', '').strip()
        address = data.get('address', '').strip()
        phone = data.get('phone', '').strip()
        description = data.get('description', '').strip() or None
        
        if not all([name, address, phone]):
            return jsonify({
                'success': False,
                'message': 'Name, address, and phone are required'
            }), 400
        
        # Create colmado
        colmado_service = ColmadoService()
        success, error_message, colmado = colmado_service.create_colmado(
            seller_id=seller_id,
            name=name,
            address=address,
            phone=phone,
            description=description
        )
        
        if not success:
            return jsonify({
                'success': False,
                'message': error_message
            }), 400
        
        # Clear session
        session.pop('temp_seller_id', None)
        
        return jsonify({
            'success': True,
            'message': 'Store registered successfully',
            'colmado_id': colmado.id
        }), 201
        
    except Exception as e:
        return jsonify({
            'success': False,
            'message': f'Server error: {str(e)}'
        }), 500


@seller_bp.route('/success', methods=['GET'])
def success_page():
    """Render success page"""
    return render_template('success.html')


@seller_bp.route('/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'service': 'Mandadito Seller Registration'
    }), 200