from flask import Blueprint, request, jsonify
from models import db, User, Item, Cart, CartItem, Order, OrderItem
import hashlib
import re
from datetime import datetime

api_bp = Blueprint('api', __name__)

# ============== CARD VALIDATION ==============

def validate_card_number(card_number, card_type):
    """Validate card number using Luhn algorithm and card type"""
    # Remove spaces and dashes
    card_number = card_number.replace(' ', '').replace('-', '')
    
    # Check if it contains only digits
    if not card_number.isdigit():
        return False, "Card number must contain only digits"
    
    # Validate card type based on card number
    card_patterns = {
        'visa': r'^4[0-9]{12}(?:[0-9]{3})?$',
        'mastercard': r'^5[1-5][0-9]{14}$',
        'amex': r'^3[47][0-9]{13}$',
        'discover': r'^6(?:011|5[0-9]{2})[0-9]{12}$'
    }
    
    if card_type.lower() not in card_patterns:
        return False, f"Invalid card type: {card_type}"
    
    # Check if card matches the pattern for its type
    if not re.match(card_patterns[card_type.lower()], card_number):
        return False, f"Card number does not match {card_type} format"
    
    # Luhn algorithm check
    digits = [int(d) for d in card_number]
    checksum = 0
    for i in range(len(digits) - 2, -1, -2):
        digits[i] *= 2
        if digits[i] > 9:
            digits[i] -= 9
    
    checksum = sum(digits) % 10
    if checksum != 0:
        return False, "Card number failed Luhn validation"
    
    return True, "Card number is valid"


def validate_expiry(month, year):
    """Validate card expiry date"""
    try:
        month = int(month)
        year = int(year)
        
        if month < 1 or month > 12:
            return False, "Expiry month must be between 1 and 12"
        
        if year < 2024:
            return False, "Card has expired"
        
        return True, "Expiry date is valid"
    except (ValueError, TypeError):
        return False, "Invalid expiry date format"


def validate_cvv(cvv, card_type):
    """Validate CVV/CVC"""
    if not cvv.isdigit():
        return False, "CVV must contain only digits"
    
    # AmEx has 4 digits, others have 3
    if card_type.lower() == 'amex':
        if len(cvv) != 4:
            return False, "AmEx CVV must be 4 digits"
    else:
        if len(cvv) != 3:
            return False, f"{card_type} CVV must be 3 digits"
    
    return True, "CVV is valid"

# ============== USER ROUTES ==============

@api_bp.route('/users', methods=['GET'])
def get_users():
    """Get all users"""
    users = User.query.all()
    return jsonify([user.to_dict() for user in users]), 200

@api_bp.route('/users/<int:user_id>', methods=['GET'])
def get_user(user_id):
    """Get a specific user"""
    user = User.query.get(user_id)
    if not user:
        return jsonify({'error': 'User not found'}), 404
    return jsonify(user.to_dict()), 200

@api_bp.route('/users', methods=['POST'])
def create_user():
    """Create a new user"""
    data = request.get_json()
    
    if not data or not all(k in data for k in ['username', 'email', 'password']):
        return jsonify({'error': 'Missing required fields'}), 400
    
    # Check if user already exists
    if User.query.filter_by(username=data['username']).first():
        return jsonify({'error': 'Username already exists'}), 409
    
    if User.query.filter_by(email=data['email']).first():
        return jsonify({'error': 'Email already exists'}), 409
    
    # Hash password
    hashed_password = hashlib.sha256(data['password'].encode()).hexdigest()
    
    user = User(
        username=data['username'],
        email=data['email'],
        password=hashed_password
    )
    
    db.session.add(user)
    db.session.commit()
    
    return jsonify({
        'message': 'User created successfully',
        'user': user.to_dict()
    }), 201

@api_bp.route('/users/<int:user_id>', methods=['PUT'])
def update_user(user_id):
    """Update a user"""
    user = User.query.get(user_id)
    if not user:
        return jsonify({'error': 'User not found'}), 404
    
    data = request.get_json()
    
    if 'username' in data:
        if User.query.filter_by(username=data['username']).first():
            return jsonify({'error': 'Username already exists'}), 409
        user.username = data['username']
    
    if 'email' in data:
        if User.query.filter_by(email=data['email']).first():
            return jsonify({'error': 'Email already exists'}), 409
        user.email = data['email']
    
    if 'password' in data:
        user.password = hashlib.sha256(data['password'].encode()).hexdigest()
    
    db.session.commit()
    
    return jsonify({
        'message': 'User updated successfully',
        'user': user.to_dict()
    }), 200

@api_bp.route('/users/<int:user_id>', methods=['DELETE'])
def delete_user(user_id):
    """Delete a user"""
    user = User.query.get(user_id)
    if not user:
        return jsonify({'error': 'User not found'}), 404
    
    db.session.delete(user)
    db.session.commit()
    
    return jsonify({'message': 'User deleted successfully'}), 200

# ============== ITEM ROUTES ==============

@api_bp.route('/items', methods=['GET'])
def get_items():
    """Get all items"""
    items = Item.query.all()
    return jsonify([item.to_dict() for item in items]), 200

@api_bp.route('/items/<int:item_id>', methods=['GET'])
def get_item(item_id):
    """Get a specific item"""
    item = Item.query.get(item_id)
    if not item:
        return jsonify({'error': 'Item not found'}), 404
    return jsonify(item.to_dict()), 200

@api_bp.route('/items', methods=['POST'])
def create_item():
    """Create a new item"""
    data = request.get_json()
    
    if not data or not all(k in data for k in ['name', 'user_id']):
        return jsonify({'error': 'Missing required fields'}), 400
    
    # Check if user exists
    user = User.query.get(data['user_id'])
    if not user:
        return jsonify({'error': 'User not found'}), 404
    
    item = Item(
        name=data['name'],
        description=data.get('description', ''),
        user_id=data['user_id']
    )
    
    db.session.add(item)
    db.session.commit()
    
    return jsonify({
        'message': 'Item created successfully',
        'item': item.to_dict()
    }), 201

@api_bp.route('/items/<int:item_id>', methods=['PUT'])
def update_item(item_id):
    """Update an item"""
    item = Item.query.get(item_id)
    if not item:
        return jsonify({'error': 'Item not found'}), 404
    
    data = request.get_json()
    
    if 'name' in data:
        item.name = data['name']
    
    if 'description' in data:
        item.description = data['description']
    
    db.session.commit()
    
    return jsonify({
        'message': 'Item updated successfully',
        'item': item.to_dict()
    }), 200

@api_bp.route('/items/<int:item_id>', methods=['DELETE'])
def delete_item(item_id):
    """Delete an item"""
    item = Item.query.get(item_id)
    if not item:
        return jsonify({'error': 'Item not found'}), 404
    
    db.session.delete(item)
    db.session.commit()
    
    return jsonify({'message': 'Item deleted successfully'}), 200

@api_bp.route('/users/<int:user_id>/items', methods=['GET'])
def get_user_items(user_id):
    """Get all items for a specific user"""
    user = User.query.get(user_id)
    if not user:
        return jsonify({'error': 'User not found'}), 404
    
    items = Item.query.filter_by(user_id=user_id).all()
    return jsonify([item.to_dict() for item in items]), 200


# ============== CART ROUTES ==============

@api_bp.route('/add-to-cart', methods=['POST'])
def add_to_cart():
    """
    Add item to cart with card payment validation
    Supports: Visa, Mastercard, American Express, Discover
    
    Request body:
    {
        "user_id": 1,
        "item_id": 1,
        "quantity": 1,
        "card_type": "visa",
        "card_details": {
            "card_number": "4532015112830366",
            "expiry_month": 12,
            "expiry_year": 2025,
            "cvv": "123"
        }
    }
    """
    data = request.get_json()
    
    # Validate required fields
    required_fields = ['user_id', 'item_id', 'quantity', 'card_type', 'card_details']
    if not data or not all(field in data for field in required_fields):
        return jsonify({
            'success': False,
            'error': 'Missing required fields',
            'required_fields': required_fields
        }), 400
    
    # Extract data
    user_id = data.get('user_id')
    item_id = data.get('item_id')
    quantity = data.get('quantity', 1)
    card_type = data.get('card_type', '').lower()
    card_details = data.get('card_details', {})
    
    # Validate card type
    valid_card_types = ['visa', 'mastercard', 'amex', 'discover']
    if card_type not in valid_card_types:
        return jsonify({
            'success': False,
            'error': f'Invalid card type. Supported types: {valid_card_types}',
            'card_type_received': card_type
        }), 400
    
    # Validate card details exist
    required_card_fields = ['card_number', 'expiry_month', 'expiry_year', 'cvv']
    if not all(field in card_details for field in required_card_fields):
        return jsonify({
            'success': False,
            'error': 'Missing card details',
            'required_card_fields': required_card_fields
        }), 400
    
    # Validate card number
    is_valid, message = validate_card_number(card_details['card_number'], card_type)
    if not is_valid:
        return jsonify({
            'success': False,
            'error': f'Card validation failed: {message}',
            'card_type': card_type
        }), 400
    
    # Validate expiry date
    is_valid, message = validate_expiry(
        card_details['expiry_month'],
        card_details['expiry_year']
    )
    if not is_valid:
        return jsonify({
            'success': False,
            'error': f'Expiry date validation failed: {message}'
        }), 400
    
    # Validate CVV
    is_valid, message = validate_cvv(card_details['cvv'], card_type)
    if not is_valid:
        return jsonify({
            'success': False,
            'error': f'CVV validation failed: {message}'
        }), 400
    
    # Validate user exists
    user = User.query.get(user_id)
    if not user:
        return jsonify({
            'success': False,
            'error': 'User not found',
            'user_id': user_id
        }), 404
    
    # Validate item exists
    item = Item.query.get(item_id)
    if not item:
        return jsonify({
            'success': False,
            'error': 'Item not found',
            'item_id': item_id
        }), 404
    
    # Validate quantity
    if quantity < 1:
        return jsonify({
            'success': False,
            'error': 'Quantity must be at least 1'
        }), 400
    
    try:
        # Get or create cart for user
        cart = Cart.query.filter_by(user_id=user_id).first()
        if not cart:
            cart = Cart(user_id=user_id)
            db.session.add(cart)
            db.session.flush()
        
        # Check if item already in cart
        cart_item = CartItem.query.filter_by(
            cart_id=cart.id,
            item_id=item_id
        ).first()
        
        if cart_item:
            # Update quantity
            cart_item.quantity += quantity
        else:
            # Add new item to cart
            cart_item = CartItem(
                cart_id=cart.id,
                item_id=item_id,
                quantity=quantity
            )
            db.session.add(cart_item)
        
        db.session.commit()
        
        return jsonify({
            'success': True,
            'message': 'Item added to cart successfully',
            'cart': {
                'cart_id': cart.id,
                'user_id': user_id,
                'item': {
                    'item_id': item.id,
                    'name': item.name,
                    'description': item.description
                },
                'quantity': cart_item.quantity
            },
            'card_info': {
                'card_type': card_type.upper(),
                'last_four': card_details['card_number'][-4:],
                'status': 'APPROVED'
            }
        }), 201
        
    except Exception as e:
        db.session.rollback()
        return jsonify({
            'success': False,
            'error': 'Failed to add item to cart',
            'details': str(e)
        }), 500


@api_bp.route('/cart/<int:user_id>', methods=['GET'])
def get_user_cart(user_id):
    """Get cart for a specific user"""
    user = User.query.get(user_id)
    if not user:
        return jsonify({'error': 'User not found'}), 404
    
    cart = Cart.query.filter_by(user_id=user_id).first()
    if not cart:
        return jsonify({
            'cart_id': None,
            'user_id': user_id,
            'items': [],
            'total_items': 0,
            'message': 'Cart is empty'
        }), 200
    
    cart_items = CartItem.query.filter_by(cart_id=cart.id).all()
    items_data = []
    
    for cart_item in cart_items:
        item = Item.query.get(cart_item.item_id)
        items_data.append({
            'item_id': item.id,
            'name': item.name,
            'description': item.description,
            'quantity': cart_item.quantity
        })
    
    return jsonify({
        'cart_id': cart.id,
        'user_id': user_id,
        'items': items_data,
        'total_items': len(items_data)
    }), 200


@api_bp.route('/cart/<int:user_id>/items/<int:item_id>', methods=['DELETE'])
def remove_from_cart(user_id, item_id):
    """Remove item from cart"""
    user = User.query.get(user_id)
    if not user:
        return jsonify({'error': 'User not found'}), 404
    
    cart = Cart.query.filter_by(user_id=user_id).first()
    if not cart:
        return jsonify({'error': 'Cart not found'}), 404
    
    cart_item = CartItem.query.filter_by(
        cart_id=cart.id,
        item_id=item_id
    ).first()
    
    if not cart_item:
        return jsonify({'error': 'Item not in cart'}), 404
    
    db.session.delete(cart_item)
    db.session.commit()
    
    return jsonify({'message': 'Item removed from cart'}), 200


@api_bp.route('/cart/<int:user_id>/clear', methods=['DELETE'])
def clear_cart(user_id):
    """Clear all items from cart"""
    user = User.query.get(user_id)
    if not user:
        return jsonify({'error': 'User not found'}), 404
    
    cart = Cart.query.filter_by(user_id=user_id).first()
    if not cart:
        return jsonify({'message': 'Cart is already empty'}), 200
    
    CartItem.query.filter_by(cart_id=cart.id).delete()
    db.session.commit()
    
    return jsonify({'message': 'Cart cleared successfully'}), 200


@api_bp.route('/checkout', methods=['POST'])
def checkout():
    """Process checkout: validate card, create Order from user's cart, clear cart"""
    data = request.get_json()
    required = ['user_id', 'card_type', 'card_details']
    if not data or not all(k in data for k in required):
        return jsonify({'success': False, 'error': 'Missing required fields', 'required': required}), 400

    user_id = data.get('user_id')
    card_type = data.get('card_type', '').lower()
    card_details = data.get('card_details', {})

    # Validate card type
    valid_card_types = ['visa', 'mastercard', 'amex', 'discover']
    if card_type not in valid_card_types:
        return jsonify({'success': False, 'error': f'Invalid card type. Supported: {valid_card_types}'}), 400

    # Validate card fields
    required_card_fields = ['card_number', 'expiry_month', 'expiry_year', 'cvv']
    if not all(field in card_details for field in required_card_fields):
        return jsonify({'success': False, 'error': 'Missing card details', 'required_card_fields': required_card_fields}), 400

    # Run validations
    is_valid, message = validate_card_number(card_details['card_number'], card_type)
    if not is_valid:
        return jsonify({'success': False, 'error': f'Card validation failed: {message}'}), 400

    is_valid, message = validate_expiry(card_details['expiry_month'], card_details['expiry_year'])
    if not is_valid:
        return jsonify({'success': False, 'error': f'Expiry validation failed: {message}'}), 400

    is_valid, message = validate_cvv(card_details['cvv'], card_type)
    if not is_valid:
        return jsonify({'success': False, 'error': f'CVV validation failed: {message}'}), 400

    # Validate user and cart
    user = User.query.get(user_id)
    if not user:
        return jsonify({'success': False, 'error': 'User not found', 'user_id': user_id}), 404

    cart = Cart.query.filter_by(user_id=user_id).first()
    if not cart:
        return jsonify({'success': False, 'error': 'Cart is empty or not found'}), 400

    cart_items = CartItem.query.filter_by(cart_id=cart.id).all()
    if not cart_items:
        return jsonify({'success': False, 'error': 'Cart has no items'}), 400

    # Calculate total and create order
    try:
        # In this simple app we use a mock unit price of $50 per item
        unit_price = 50.0
        total = 0.0
        for ci in cart_items:
            total += ci.quantity * unit_price

        order = Order(
            user_id=user_id, 
            total_amount=total,
            status='pending',
            card_type=card_type.upper(),
            card_last_four=card_details['card_number'][-4:],
            card_expiry_month=card_details['expiry_month'],
            card_expiry_year=card_details['expiry_year']
        )
        db.session.add(order)
        db.session.flush()

        for ci in cart_items:
            oi = OrderItem(order_id=order.id, item_id=ci.item_id, quantity=ci.quantity, unit_price=unit_price)
            db.session.add(oi)

        # Clear cart items
        CartItem.query.filter_by(cart_id=cart.id).delete()

        db.session.commit()

        return jsonify({
            'success': True,
            'message': 'Order submitted successfully and is pending admin confirmation',
            'order': order.to_dict(),
            'card_info': {
                'card_type': card_type.upper(),
                'last_four': card_details['card_number'][-4:],
                'status': 'PENDING APPROVAL'
            }
        }), 201

    except Exception as e:
        db.session.rollback()
        return jsonify({'success': False, 'error': 'Checkout failed', 'details': str(e)}), 500


# ============== ADMIN ROUTES ==============

@api_bp.route('/admin/orders', methods=['GET'])
def get_admin_orders():
    """Get all orders for admin dashboard"""
    # In a real app, you'd check for admin authentication here
    # For now, we'll allow access to all orders
    
    orders = Order.query.order_by(Order.created_at.desc()).all()
    orders_data = []
    
    for order in orders:
        user = User.query.get(order.user_id)
        order_items = OrderItem.query.filter_by(order_id=order.id).all()
        
        items_data = []
        for oi in order_items:
            item = Item.query.get(oi.item_id)
            items_data.append({
                'item_id': item.id,
                'name': item.name,
                'quantity': oi.quantity,
                'unit_price': oi.unit_price,
                'subtotal': oi.quantity * oi.unit_price
            })
        
        orders_data.append({
            'order': order.to_dict(),
            'user': {
                'id': user.id,
                'username': user.username,
                'email': user.email
            },
            'items': items_data,
            'total_items': len(items_data)
        })
    
    return jsonify({
        'orders': orders_data,
        'total_orders': len(orders_data)
    }), 200


@api_bp.route('/admin/orders/<int:order_id>/confirm', methods=['PUT'])
def confirm_order(order_id):
    """Confirm an order (admin only)"""
    order = Order.query.get(order_id)
    if not order:
        return jsonify({'success': False, 'error': 'Order not found'}), 404
    
    if order.status != 'pending':
        return jsonify({'success': False, 'error': f'Order is already {order.status}'}), 400
    
    try:
        order.status = 'confirmed'
        order.confirmed_at = datetime.utcnow()
        db.session.commit()
        
        return jsonify({
            'success': True,
            'message': 'Order confirmed successfully',
            'order': order.to_dict()
        }), 200
        
    except Exception as e:
        db.session.rollback()
        return jsonify({'success': False, 'error': 'Failed to confirm order', 'details': str(e)}), 500


@api_bp.route('/admin/orders/<int:order_id>/cancel', methods=['PUT'])
def cancel_order(order_id):
    """Cancel an order (admin only)"""
    order = Order.query.get(order_id)
    if not order:
        return jsonify({'success': False, 'error': 'Order not found'}), 404
    
    if order.status != 'pending':
        return jsonify({'success': False, 'error': f'Order is already {order.status}'}), 400
    
    try:
        order.status = 'cancelled'
        db.session.commit()
        
        return jsonify({
            'success': True,
            'message': 'Order cancelled successfully',
            'order': order.to_dict()
        }), 200
        
    except Exception as e:
        db.session.rollback()
        return jsonify({'success': False, 'error': 'Failed to cancel order', 'details': str(e)}), 500