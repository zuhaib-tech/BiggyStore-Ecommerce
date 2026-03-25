#!/usr/bin/env python3
"""
Simple Add to Cart Test Script
Tests the add to cart function with all card types (Visa, Mastercard, AmEx, Discover)
"""

import requests
import json
from datetime import datetime

API_URL = "http://localhost:5000/api"

def print_header(title):
    print("\n" + "="*70)
    print(f"  {title}".center(70))
    print("="*70 + "\n")

def print_result(test_name, success, response_data):
    status = "✅ PASS" if success else "❌ FAIL"
    print(f"{status} - {test_name}")
    if isinstance(response_data, dict):
        print(f"     Response: {json.dumps(response_data, indent=6)}\n")
    else:
        print(f"     Response: {response_data}\n")

# Test Data
test_cards = {
    "visa": {
        "card_number": "4532015112830366",
        "expiry_month": 12,
        "expiry_year": 2025,
        "cvv": "123"
    },
    "mastercard": {
        "card_number": "5425233010103442",
        "expiry_month": 6,
        "expiry_year": 2026,
        "cvv": "456"
    },
    "amex": {
        "card_number": "374245455400126",
        "expiry_month": 8,
        "expiry_year": 2025,
        "cvv": "1234"
    },
    "discover": {
        "card_number": "6011601160116611",
        "expiry_month": 3,
        "expiry_year": 2027,
        "cvv": "789"
    }
}

def main():
    print_header("ADD TO CART TEST - ALL CARD TYPES")
    
    passed = 0
    failed = 0
    
    # Test 1: Create a test user first
    print("Creating test user...")
    user_data = {
        "username": f"testuser_{datetime.now().timestamp()}",
        "email": f"test_{datetime.now().timestamp()}@test.com",
        "password": "password123"
    }
    
    try:
        response = requests.post(f"{API_URL}/users", json=user_data)
        if response.status_code == 201:
            user = response.json()['user']
            user_id = user['id']
            print(f"✅ User created successfully. User ID: {user_id}\n")
        else:
            user_id = 1  # Use default user
            print(f"⚠️  Using default user ID: {user_id}\n")
    except Exception as e:
        print(f"❌ Error creating user: {str(e)}\n")
        user_id = 1
    
    # Test 2: Create sample items
    print("Creating sample products...")
    items = []
    sample_items = [
        {"name": "Red T-Shirt", "description": "Red printed t-shirt"},
        {"name": "Blue T-Shirt", "description": "Blue printed t-shirt"},
        {"name": "Green T-Shirt", "description": "Green printed t-shirt"},
        {"name": "Black T-Shirt", "description": "Black printed t-shirt"}
    ]
    
    for item_data in sample_items:
        item_payload = {**item_data, "user_id": user_id}
        try:
            response = requests.post(f"{API_URL}/items", json=item_payload)
            if response.status_code == 201:
                item = response.json()['item']
                items.append(item)
        except Exception as e:
            print(f"Error creating item: {e}")
    
    print(f"✅ Created {len(items)} sample products\n")
    
    # Test 3: Add to cart with different card types
    print_header("TESTING ADD TO CART WITH ALL CARD TYPES")
    
    card_types = list(test_cards.keys())
    for idx, card_type in enumerate(card_types):
        if idx < len(items):
            item = items[idx]
            card = test_cards[card_type]
            
            payload = {
                "user_id": user_id,
                "item_id": item['id'],
                "quantity": 1,
                "card_type": card_type,
                "card_details": card
            }
            
            try:
                response = requests.post(f"{API_URL}/add-to-cart", json=payload)
                success = response.status_code in [200, 201]
                data = response.json()
                
                print_result(
                    f"Add to Cart with {card_type.upper()}",
                    success,
                    data
                )
                
                if success:
                    passed += 1
                else:
                    failed += 1
                    
            except Exception as e:
                print_result(f"Add to Cart with {card_type.upper()}", False, str(e))
                failed += 1
    
    # Test 4: View cart
    print_header("VIEWING CART")
    
    try:
        response = requests.get(f"{API_URL}/cart/{user_id}")
        if response.status_code == 200:
            cart_data = response.json()
            print_result("Get Cart", True, cart_data)
            passed += 1
        else:
            print_result("Get Cart", False, response.json())
            failed += 1
    except Exception as e:
        print_result("Get Cart", False, str(e))
        failed += 1
    
    # Test 5: Test invalid card
    print_header("TESTING INVALID CARD")
    
    if len(items) > 0:
        payload = {
            "user_id": user_id,
            "item_id": items[0]['id'],
            "quantity": 1,
            "card_type": "visa",
            "card_details": {
                "card_number": "0000000000000000",
                "expiry_month": 12,
                "expiry_year": 2025,
                "cvv": "000"
            }
        }
        
        try:
            response = requests.post(f"{API_URL}/add-to-cart", json=payload)
            success = response.status_code >= 400  # Should fail
            data = response.json()
            
            print_result("Invalid Card Rejection", success, data)
            
            if success:
                passed += 1
            else:
                failed += 1
        except Exception as e:
            print_result("Invalid Card Rejection", False, str(e))
            failed += 1
    
    # Summary
    print_header("TEST SUMMARY")
    total = passed + failed
    success_rate = (passed / total * 100) if total > 0 else 0
    
    print(f"Total Tests: {total}")
    print(f"✅ Passed: {passed}")
    print(f"❌ Failed: {failed}")
    print(f"Success Rate: {success_rate:.1f}%\n")
    
    if failed == 0:
        print("🎉 ALL TESTS PASSED!\n")
    else:
        print(f"⚠️  {failed} test(s) failed.\n")

if __name__ == "__main__":
    main()
