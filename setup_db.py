#!/usr/bin/env python3
"""
Setup script to create sample data for testing
"""

import sys
sys.path.insert(0, 'e:\\acp project')

from app import app, db
from models import User, Item

def setup_database():
    """Create sample users and items"""
    
    with app.app_context():
        print("Setting up database with sample data...\n")
        
        # Create sample user
        user = User.query.filter_by(username='testuser').first()
        if not user:
            user = User(
                username='testuser',
                email='testuser@example.com',
                password='hashed_password_here'
            )
            db.session.add(user)
            db.session.commit()
            print(f"✅ Created user: testuser (ID: {user.id})")
        else:
            print(f"✅ User already exists: testuser (ID: {user.id})")
        
        # Create sample items
        sample_items = [
            {'name': 'Red Printed T-Shirt', 'description': 'High quality red printed t-shirt', 'price': 50.00},
            {'name': 'Blue Printed T-Shirt', 'description': 'High quality blue printed t-shirt', 'price': 60.00},
            {'name': 'Green Printed T-Shirt', 'description': 'High quality green printed t-shirt', 'price': 55.00},
            {'name': 'Black Printed T-Shirt', 'description': 'High quality black printed t-shirt', 'price': 65.00},
        ]
        
        for item_data in sample_items:
            item = Item.query.filter_by(name=item_data['name']).first()
            if not item:
                item = Item(
                    name=item_data['name'],
                    description=item_data['description'],
                    user_id=user.id
                )
                db.session.add(item)
                db.session.commit()
                print(f"✅ Created item: {item.name} (ID: {item.id})")
            else:
                print(f"✅ Item already exists: {item.name} (ID: {item.id})")
        
        print("\n✅ Database setup completed successfully!")
        print(f"\nTest Credentials:")
        print(f"  User ID: {user.id}")
        print(f"  Username: {user.username}")
        print(f"  Email: {user.email}")
        
        # Print all items
        print(f"\nAvailable Items:")
        items = Item.query.filter_by(user_id=user.id).all()
        for item in items:
            print(f"  - {item.name} (ID: {item.id})")

if __name__ == '__main__':
    setup_database()
