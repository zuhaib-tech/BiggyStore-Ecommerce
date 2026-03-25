#!/usr/bin/env python
"""Quick test to verify database seeding and API functionality"""

import requests
import json
from models import db, User, Item, Cart, CartItem
from app import app

BASE_URL = 'http://localhost:5000/api'

# First, check database state
with app.app_context():
    print("=" * 60)
    print("DATABASE STATE")
    print("=" * 60)
    users = User.query.all()
    items = Item.query.all()
    print(f"Users in database: {len(users)}")
    for u in users:
        print(f"  - ID {u.id}: {u.username} ({u.email})")
    
    print(f"\nItems in database: {len(items)}")
    for it in items:
        print(f"  - ID {it.id}: {it.name} (user_id: {it.user_id})")
    
    print("\n" + "=" * 60)
    print("API TEST: ADD TO CART")
    print("=" * 60)

# Test add-to-cart API
if users and items:
    user_id = users[0].id
    item_id = items[0].id
    
    payload = {
        "user_id": user_id,
        "item_id": item_id,
        "quantity": 1,
        "card_type": "visa",
        "card_details": {
            "card_number": "4532015112830366",
            "expiry_month": 12,
            "expiry_year": 2025,
            "cvv": "123"
        }
    }
    
    print(f"Testing add-to-cart with:")
    print(f"  User ID: {user_id}")
    print(f"  Item ID: {item_id}")
    print(f"  Payload: {json.dumps(payload, indent=2)}")
    
    try:
        response = requests.post(f"{BASE_URL}/add-to-cart", json=payload)
        print(f"\nResponse Status: {response.status_code}")
        print(f"Response Body:\n{json.dumps(response.json(), indent=2)}")
    except Exception as e:
        print(f"ERROR: {e}")
else:
    print("ERROR: No users or items in database!")
    print("Please ensure database seeding is working.")
