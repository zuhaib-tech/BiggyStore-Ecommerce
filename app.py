from flask import Flask, jsonify, render_template
from flask_cors import CORS
from models import db, init_db, User, Item
import hashlib
from routes import api_bp

# Initialize Flask app
app = Flask(__name__)

# Configuration
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///acp_database.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['JSON_SORT_KEYS'] = False

# Initialize extensions
db.init_app(app)
CORS(app)

# Register blueprints
app.register_blueprint(api_bp, url_prefix='/api')

# Create tables and initialize database
with app.app_context():
    init_db()
    # Seed a demo user and sample items if they don't exist so frontend product IDs match DB
    try:
        # Seed admin user
        if not User.query.filter_by(username='admin').first():
            admin_password = hashlib.sha256('admin123'.encode()).hexdigest()
            admin_user = User(username='admin', email='admin@example.com', password=admin_password, role='admin')
            db.session.add(admin_user)
            db.session.commit()
            print("✅ Admin user created: admin/admin123")

        if User.query.count() == 1:  # Only admin exists
            demo_password = hashlib.sha256('demo123'.encode()).hexdigest()
            demo_user = User(username='demo', email='demo@example.com', password=demo_password, role='user')
            db.session.add(demo_user)
            db.session.commit()

        if Item.query.count() == 0:
            user = User.query.filter_by(role='user').first()
            if user:
                sample_items = [
                    {'name': 'Red Printed T-Shirt', 'description': 'Quality red printed t-shirt', 'image': 'https://images.unsplash.com/photo-1521572163474-6864f9cf17ab?w=400&h=400&fit=crop'},
                    {'name': 'Blue Printed T-Shirt', 'description': 'Quality blue printed t-shirt', 'image': 'https://images.unsplash.com/photo-1576566588028-4147f3842f27?w=400&h=400&fit=crop'},
                    {'name': 'Green Printed T-Shirt', 'description': 'Quality green printed t-shirt', 'image': 'https://images.unsplash.com/photo-1586790170083-2f9ceadc732d?w=400&h=400&fit=crop'},
                    {'name': 'Black Printed T-Shirt', 'description': 'Quality black printed t-shirt', 'image': 'https://images.unsplash.com/photo-1503341504253-dff4815485f1?w=400&h=400&fit=crop'},
                ]
                for s in sample_items:
                    item = Item(name=s['name'], description=s['description'], image=s['image'], user_id=user.id)
                    db.session.add(item)
                db.session.commit()
    except Exception:
        # If seeding fails (e.g., DB locked) just continue — DB was initialized above
        pass

# Error handlers
@app.errorhandler(404)
def not_found(error):
    return jsonify({'error': 'Not found'}), 404

@app.errorhandler(500)
def server_error(error):
    return jsonify({'error': 'Server error'}), 500

# HTML Routes
@app.route('/')
def home():  # FUNCTION NAME 'home'
    return render_template('index.html')

@app.route('/account')
def account():
    return render_template('account.html')

@app.route('/cart')
def cart():
    return render_template('cart.html')

@app.route('/products')
def products():
    return render_template('products.html')  

@app.route('/productdetails')
def productdetails():
    return render_template('productdetails.html')

@app.route('/demo')
def demo():
    return render_template('demo.html')

@app.route('/checkout')
def checkout_page():
    return render_template('checkout.html')

@app.route('/about')
def about_page():
    return render_template('about.html')

@app.route('/contact')
def contact_page():
    return render_template('contact.html')

@app.route('/admin')
def admin_dashboard():
    return render_template('admin.html')

if __name__ == '__main__':
    print("✅ Server starting...")
    app.run(debug=True, host='0.0.0.0', port=5000)