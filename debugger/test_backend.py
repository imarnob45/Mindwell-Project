import requests
BASE = "http://127.0.0.1:5000"

def test():
    try:
        # Login
        print("Logging in...")
        res = requests.post(f"{BASE}/auth/login", json={"email": "alice@test.com", "password": "password123"}).json()
        if res['status'] == 'error': 
            print("Login Failed. Did you run populate_db.py?")
            return
        
        uid = res['user']['user_id']
        print(f"Logged in ID: {uid}")
        
        # Chat
        print("Testing AI...")
        chat = requests.post(f"{BASE}/ai/chat", json={"user_id": uid, "message": "Who is available?"}).json()
        print(f"AI Reply: {chat.get('reply', chat)}")

    except Exception as e:
        print(f"Connection Error: {e}")
        print("Make sure 'python app.py' is running in a SEPARATE terminal!")

if __name__ == "__main__":
    test()