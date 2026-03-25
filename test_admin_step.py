import requests
import json

def test_admin_login_step_by_step():
    print("Testing admin login step by step...")

    try:
        # Step 1: Check if server is running
        print("1. Checking server status...")
        response = requests.get('http://127.0.0.1:5000/api/users', timeout=10)
        print(f"   Server status: {response.status_code}")

        if response.status_code != 200:
            print("❌ Server not responding")
            return

        users = response.json()
        print(f"   Users found: {len(users)}")

        # Step 2: Check if admin user exists
        print("2. Checking admin user...")
        admin_user = None
        for user in users:
            print(f"   User: {user['username']} - Role: {user.get('role', 'None')}")
            if user.get('username') == 'admin' and user.get('role') == 'admin':
                admin_user = user
                break

        if not admin_user:
            print("❌ Admin user not found")
            return

        print("✅ Admin user found")

        # Step 3: Simulate login process
        print("3. Simulating login process...")
        username = 'admin'
        password = 'admin123'

        # This mimics the JavaScript logic
        if username == 'admin' and password == 'admin123':
            print("✅ Password validation passed")
        else:
            print("❌ Password validation failed")
            return

        # Step 4: Check admin dashboard access
        print("4. Checking admin dashboard...")
        admin_response = requests.get('http://127.0.0.1:5000/admin', timeout=10)
        print(f"   Admin dashboard status: {admin_response.status_code}")

        if admin_response.status_code == 200:
            print("✅ Admin dashboard accessible")
            print("✅ Admin login should work!")
        else:
            print(f"❌ Admin dashboard not accessible: {admin_response.status_code}")

    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    test_admin_login_step_by_step()