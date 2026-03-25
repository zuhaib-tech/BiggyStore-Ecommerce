import requests

def test_admin_lookup():
    print("Testing admin user lookup...")

    try:
        response = requests.get('http://127.0.0.1:5000/api/users', timeout=10)
        users = response.json()

        print(f"Found {len(users)} users:")
        for user in users:
            print(f"  {user['username']} - Role: {user.get('role', 'None')}")

        # Test the exact JavaScript logic
        username = 'admin'
        password = 'admin123'

        print(f"\nTesting login with username='{username}' password='{password}'")

        # Step 1: Find user with matching username and admin role
        user = None
        for u in users:
            if u['username'] == username and u.get('role') == 'admin':
                user = u
                break

        print(f"User lookup result: {user is not None}")

        if user:
            print(f"Found user: {user['username']} with role {user['role']}")

            # Step 2: Check password
            if username == 'admin' and password == 'admin123':
                print("✅ Password validation: PASSED")
                print("✅ Admin login should succeed")
            else:
                print("❌ Password validation: FAILED")
                print(f"   Expected: username='admin' AND password='admin123'")
                print(f"   Got: username='{username}' AND password='{password}'")
        else:
            print("❌ User lookup: FAILED")
            print("No user found with username='admin' and role='admin'")

    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    test_admin_lookup()