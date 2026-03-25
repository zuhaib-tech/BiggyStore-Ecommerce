"""Seed sample items and users for testing"""
from app import app
from models import db, User, Item, Cart, Order
import hashlib

with app.app_context():
    # Check existing users
    users = User.query.all()
    print(f"Found {len(users)} users:")
    for u in users:
        print(f"  ID {u.id}: {u.username}")
    
    # Get first user (or create demo user)
    user = users[0] if users else None
    if not user:
        demo_password = hashlib.sha256('demo123'.encode()).hexdigest()
        user = User(username='demo', email='demo@example.com', password=demo_password)
        db.session.add(user)
        db.session.commit()
        print(f"Created demo user ID: {user.id}")
    
    # Check if items exist
    existing_items = Item.query.all()
    if existing_items:
        print(f"\n{len(existing_items)} items already exist")
        for it in existing_items:
            print(f"  ID {it.id}: {it.name}")
    else:
        print("\nSeeding items...")
        sample_items = [
            {'name': 'Red Printed T-Shirt', 'description': 'Quality red printed t-shirt'},
            {'name': 'Blue Printed T-Shirt', 'description': 'Quality blue printed t-shirt'},
            {'name': 'Green Printed T-Shirt', 'description': 'Quality green printed t-shirt'},
            {'name': 'Black Printed T-Shirt', 'description': 'Quality black printed t-shirt'},
        ]
        for s in sample_items:
            item = Item(name=s['name'], description=s['description'], user_id=user.id)
            db.session.add(item)
            print(f"  Added: {s['name']}")
        db.session.commit()
        
        # Show created items
        items = Item.query.all()
        print(f"\nCreated {len(items)} items:")
        for it in items:
            print(f"  ID {it.id}: {it.name}")
    
    print("\n✅ Seeding complete!")
