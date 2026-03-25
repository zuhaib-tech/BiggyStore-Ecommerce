#!/usr/bin/env python3
"""
Test script to verify admin login functionality
"""
import requests
import json

BASE_URL = "http://127.0.0.1:5000"

def test_admin_user_exists():
    """Test if admin user exists in the database"""
    try:
        response = requests.get(f"{BASE_URL}/api/users")
        if response.status_code == 200:
            users = response.json()
            admin_user = next((user for user in users if user.get('role') == 'admin'), None)
            if admin_user:
                print(f"✅ Admin user found: {admin_user['username']} (ID: {admin_user['id']})")
                return True
            else:
                print("❌ Admin user not found")
                return False
        else:
            print(f"❌ Failed to get users: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Error testing admin user: {e}")
        return False

def test_admin_orders_endpoint():
    """Test if admin orders endpoint works"""
    try:
        response = requests.get(f"{BASE_URL}/api/admin/orders")
        if response.status_code == 200:
            orders = response.json()
            print(f"✅ Admin orders endpoint works. Found {len(orders)} orders.")
            return True
        else:
            print(f"❌ Admin orders endpoint failed: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Error testing admin orders: {e}")
        return False

def test_admin_dashboard_route():
    """Test if admin dashboard route exists"""
    try:
        response = requests.get(f"{BASE_URL}/admin")
        if response.status_code == 200:
            print("✅ Admin dashboard route works")
            return True
        else:
            print(f"❌ Admin dashboard route failed: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Error testing admin dashboard: {e}")
        return False

if __name__ == "__main__":
    print("🧪 Testing admin functionality...\n")

    success_count = 0
    total_tests = 3

    if test_admin_user_exists():
        success_count += 1

    if test_admin_orders_endpoint():
        success_count += 1

    if test_admin_dashboard_route():
        success_count += 1

    print(f"\n📊 Test Results: {success_count}/{total_tests} passed")

    if success_count == total_tests:
        print("🎉 All admin functionality tests passed!")
        print("\n📝 Manual Testing Instructions:")
        print("1. Open http://127.0.0.1:5000/account in your browser")
        print("2. Click the 'Admin' tab")
        print("3. Login with username: 'admin', password: 'admin123'")
        print("4. You should be redirected to the admin dashboard")
    else:
        print("❌ Some tests failed. Check the server logs for details.")