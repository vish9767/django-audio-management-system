import requests
import json

BASE_URL = "http://localhost:8000/api"

def test_api():
    print("=" * 50)
    print("Testing Audio Management System API")
    print("=" * 50)
    
    print("\n1. Creating a test user...")
    user_data = {
        "username": "test_user_" + str(hash("test") % 10000),
        "email": "test@example.com",
        "first_name": "Test",
        "last_name": "User",
        "phone": "1234567890",
        "bio": "This is a test user created by the API test script"
    }
    
    try:
        response = requests.post(f"{BASE_URL}/users/", json=user_data)
        if response.status_code == 201:
            user = response.json()
            print(f"✅ User created successfully! ID: {user['id']}")
            print(f"   Username: {user['username']}")
            print(f"   Email: {user['email']}")
            user_id = user['id']
        else:
            print(f"❌ Failed to create user: {response.status_code}")
            print(response.text)
            return
    except Exception as e:
        print(f"❌ Error: {e}")
        return
    
    print("\n2. Fetching all users...")
    try:
        response = requests.get(f"{BASE_URL}/users/")
        if response.status_code == 200:
            users = response.json()
            if isinstance(users, dict) and 'results' in users:
                users = users['results']
            print(f"✅ Found {len(users)} user(s)")
            for u in users[:3]:
                print(f"   - {u['username']} ({u['email']})")
        else:
            print(f"❌ Failed to fetch users: {response.status_code}")
    except Exception as e:
        print(f"❌ Error: {e}")
    
    print(f"\n3. Fetching details for user ID {user_id}...")
    try:
        response = requests.get(f"{BASE_URL}/users/{user_id}/")
        if response.status_code == 200:
            user_details = response.json()
            print(f"✅ User details retrieved")
            print(f"   Name: {user_details['first_name']} {user_details['last_name']}")
            print(f"   Audio files: {user_details['audio_files_count']}")
        else:
            print(f"❌ Failed to fetch user details: {response.status_code}")
    except Exception as e:
        print(f"❌ Error: {e}")
    
    print(f"\n4. Updating user bio...")
    try:
        update_data = {"bio": "Updated bio via API test script"}
        response = requests.patch(f"{BASE_URL}/users/{user_id}/", json=update_data)
        if response.status_code == 200:
            updated_user = response.json()
            print(f"✅ User updated successfully")
            print(f"   New bio: {updated_user['bio']}")
        else:
            print(f"❌ Failed to update user: {response.status_code}")
    except Exception as e:
        print(f"❌ Error: {e}")
    
    print("\n5. Audio file upload test...")
    print("   ℹ️  To test audio file upload, you need an actual audio file.")
    print("   ℹ️  Use the web interface at http://localhost:8000/")
    print(f"   ℹ️  Or use curl/Postman to upload to /api/audio-files/")
    print(f"   ℹ️  Required fields: user={user_id}, title, audio_file")
    
    print("\n6. Fetching all audio files...")
    try:
        response = requests.get(f"{BASE_URL}/audio-files/")
        if response.status_code == 200:
            audio_files = response.json()
            if isinstance(audio_files, dict) and 'results' in audio_files:
                audio_files = audio_files['results']
            print(f"✅ Found {len(audio_files)} audio file(s)")
            for audio in audio_files[:3]:
                print(f"   - {audio['title']} by user {audio['user']}")
        else:
            print(f"❌ Failed to fetch audio files: {response.status_code}")
    except Exception as e:
        print(f"❌ Error: {e}")
    
    print(f"\n7. Fetching audio files for user {user_id}...")
    try:
        response = requests.get(f"{BASE_URL}/audio-files/?user={user_id}")
        if response.status_code == 200:
            audio_files = response.json()
            if isinstance(audio_files, dict) and 'results' in audio_files:
                audio_files = audio_files['results']
            print(f"✅ User has {len(audio_files)} audio file(s)")
        else:
            print(f"❌ Failed to fetch user's audio files: {response.status_code}")
    except Exception as e:
        print(f"❌ Error: {e}")
    
    print("\n" + "=" * 50)
    print("API Test Complete!")
    print("=" * 50)
    print(f"\nTest user ID: {user_id}")
    print(f"Web interface: http://localhost:8000/user/{user_id}/")
    print(f"API endpoint: {BASE_URL}/users/{user_id}/")
    print("\nNext steps:")
    print("1. Visit the web interface to upload audio files")
    print("2. Test the audio player functionality")
    print("3. Try editing and deleting audio files")

if __name__ == "__main__":
    test_api()
