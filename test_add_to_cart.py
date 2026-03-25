"""
Test script for Add to Cart functionality with all card types
Tests Visa, Mastercard, American Express, and Discover cards
"""

import requests
import json
from datetime import datetime, timedelta

# Configuration
BASE_URL = "http://localhost:5000/api"
TEST_RESULTS = []

# Card types and test data
CARD_TYPES = {
    "visa": {
        "card_number": "4532015112830366",
        "card_name": "Visa",
        "expiry_month": 12,
        "expiry_year": datetime.now().year + 2,
        "cvv": "123"
    },
    "mastercard": {
        "card_number": "5425233010103442",
        "card_name": "Mastercard",
        "expiry_month": 6,
        "expiry_year": datetime.now().year + 3,
        "cvv": "456"
    },
    "amex": {
        "card_number": "374245455400126",
        "card_name": "American Express",
        "expiry_month": 8,
        "expiry_year": datetime.now().year + 2,
        "cvv": "1234"
    },
    "discover": {
        "card_number": "6011601160116611",
        "card_name": "Discover",
        "expiry_month": 3,
        "expiry_year": datetime.now().year + 4,
        "cvv": "789"
    }
}

# Test products/items
TEST_ITEMS = [
    {"name": "Red Printed T-Shirt", "price": 50.00, "quantity": 1},
    {"name": "Blue Printed T-Shirt", "price": 75.00, "quantity": 2},
    {"name": "Green Printed T-Shirt", "price": 60.00, "quantity": 1},
    {"name": "Black Printed T-Shirt", "price": 55.00, "quantity": 3}
]


def log_result(test_name, status, message, details=None):
    """Log test results"""
    result = {
        "test": test_name,
        "status": status,
        "message": message,
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }
    if details:
        result["details"] = details
    TEST_RESULTS.append(result)
    print(f"\n{'✅' if status == 'PASS' else '❌'} {test_name}: {message}")
    if details:
        print(f"   Details: {details}")


def test_add_to_cart_visa():
    """Test add to cart with Visa card"""
    try:
        payload = {
            "item": TEST_ITEMS[0],
            "card_type": "visa",
            "card_details": CARD_TYPES["visa"]
        }
        response = requests.post(f"{BASE_URL}/add-to-cart", json=payload)
        
        if response.status_code == 200 or response.status_code == 201:
            log_result("Add to Cart - Visa", "PASS", "Visa card accepted", response.json())
            return True
        else:
            log_result("Add to Cart - Visa", "FAIL", f"Status code: {response.status_code}", response.text)
            return False
    except Exception as e:
        log_result("Add to Cart - Visa", "FAIL", f"Exception: {str(e)}", None)
        return False


def test_add_to_cart_mastercard():
    """Test add to cart with Mastercard"""
    try:
        payload = {
            "item": TEST_ITEMS[1],
            "card_type": "mastercard",
            "card_details": CARD_TYPES["mastercard"]
        }
        response = requests.post(f"{BASE_URL}/add-to-cart", json=payload)
        
        if response.status_code == 200 or response.status_code == 201:
            log_result("Add to Cart - Mastercard", "PASS", "Mastercard accepted", response.json())
            return True
        else:
            log_result("Add to Cart - Mastercard", "FAIL", f"Status code: {response.status_code}", response.text)
            return False
    except Exception as e:
        log_result("Add to Cart - Mastercard", "FAIL", f"Exception: {str(e)}", None)
        return False


def test_add_to_cart_amex():
    """Test add to cart with American Express"""
    try:
        payload = {
            "item": TEST_ITEMS[2],
            "card_type": "amex",
            "card_details": CARD_TYPES["amex"]
        }
        response = requests.post(f"{BASE_URL}/add-to-cart", json=payload)
        
        if response.status_code == 200 or response.status_code == 201:
            log_result("Add to Cart - American Express", "PASS", "AmEx card accepted", response.json())
            return True
        else:
            log_result("Add to Cart - American Express", "FAIL", f"Status code: {response.status_code}", response.text)
            return False
    except Exception as e:
        log_result("Add to Cart - American Express", "FAIL", f"Exception: {str(e)}", None)
        return False


def test_add_to_cart_discover():
    """Test add to cart with Discover"""
    try:
        payload = {
            "item": TEST_ITEMS[3],
            "card_type": "discover",
            "card_details": CARD_TYPES["discover"]
        }
        response = requests.post(f"{BASE_URL}/add-to-cart", json=payload)
        
        if response.status_code == 200 or response.status_code == 201:
            log_result("Add to Cart - Discover", "PASS", "Discover card accepted", response.json())
            return True
        else:
            log_result("Add to Cart - Discover", "FAIL", f"Status code: {response.status_code}", response.text)
            return False
    except Exception as e:
        log_result("Add to Cart - Discover", "FAIL", f"Exception: {str(e)}", None)
        return False


def test_add_to_cart_invalid_card():
    """Test add to cart with invalid card"""
    try:
        payload = {
            "item": TEST_ITEMS[0],
            "card_type": "invalid",
            "card_details": {"card_number": "0000000000000000"}
        }
        response = requests.post(f"{BASE_URL}/add-to-cart", json=payload)
        
        if response.status_code >= 400:
            log_result("Add to Cart - Invalid Card", "PASS", "Invalid card rejected correctly", response.json())
            return True
        else:
            log_result("Add to Cart - Invalid Card", "FAIL", "Invalid card was not rejected", response.json())
            return False
    except Exception as e:
        log_result("Add to Cart - Invalid Card", "FAIL", f"Exception: {str(e)}", None)
        return False


def test_add_to_cart_multiple_items():
    """Test adding multiple items with different cards"""
    try:
        results = []
        cards = ["visa", "mastercard", "amex", "discover"]
        
        for idx, card_type in enumerate(cards):
            payload = {
                "item": TEST_ITEMS[idx],
                "card_type": card_type,
                "card_details": CARD_TYPES[card_type]
            }
            response = requests.post(f"{BASE_URL}/add-to-cart", json=payload)
            results.append({
                "card_type": card_type,
                "status_code": response.status_code,
                "success": response.status_code in [200, 201]
            })
        
        all_success = all(r["success"] for r in results)
        if all_success:
            log_result("Add to Cart - Multiple Items", "PASS", "All card types accepted", results)
            return True
        else:
            log_result("Add to Cart - Multiple Items", "FAIL", "Some cards were rejected", results)
            return False
    except Exception as e:
        log_result("Add to Cart - Multiple Items", "FAIL", f"Exception: {str(e)}", None)
        return False


def print_test_summary():
    """Print summary of all test results"""
    print("\n" + "="*80)
    print("TEST SUMMARY - ADD TO CART FUNCTIONALITY".center(80))
    print("="*80)
    
    passed = sum(1 for r in TEST_RESULTS if r["status"] == "PASS")
    failed = sum(1 for r in TEST_RESULTS if r["status"] == "FAIL")
    
    print(f"\nTotal Tests: {len(TEST_RESULTS)}")
    print(f"✅ Passed: {passed}")
    print(f"❌ Failed: {failed}")
    print(f"Success Rate: {(passed/len(TEST_RESULTS)*100):.1f}%")
    
    print("\n" + "-"*80)
    print("DETAILED RESULTS:")
    print("-"*80)
    for result in TEST_RESULTS:
        status_icon = "✅" if result["status"] == "PASS" else "❌"
        print(f"\n{status_icon} {result['test']}")
        print(f"   Message: {result['message']}")
        if result.get("details"):
            print(f"   Details: {json.dumps(result['details'], indent=6)}")
    
    print("\n" + "="*80)


def run_all_tests():
    """Run all tests"""
    print("="*80)
    print("STARTING ADD TO CART TESTS WITH ALL CARD TYPES".center(80))
    print("="*80)
    print(f"\nTarget URL: {BASE_URL}")
    print(f"Test Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    
    print("\n" + "-"*80)
    print("Running Tests...")
    print("-"*80)
    
    test_add_to_cart_visa()
    test_add_to_cart_mastercard()
    test_add_to_cart_amex()
    test_add_to_cart_discover()
    test_add_to_cart_invalid_card()
    test_add_to_cart_multiple_items()
    
    print_test_summary()


if __name__ == "__main__":
    run_all_tests()
