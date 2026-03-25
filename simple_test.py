#!/usr/bin/env python3
import requests

BASE_URL = "http://127.0.0.1:5000"

def test_api():
    try:
        response = requests.get(f"{BASE_URL}/api/users", timeout=5)
        print(f"Status: {response.status_code}")
        if response.status_code == 200:
            users = response.json()
            print(f"Found {len(users)} users")
            for user in users:
                print(f"User: {user.get('username')}, Role: {user.get('role')}")
        else:
            print(f"Error: {response.text}")
    except Exception as e:
        print(f"Connection error: {e}")

if __name__ == "__main__":
    test_api()