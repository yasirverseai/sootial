import requests
import json
import os

# Base URL for the API
BASE_URL = 'http://localhost:5000'

def test_api():
    """Test the API endpoints."""
    print("Testing Mini-Social Media API...")
    
    # Test user registration
    print("\n1. Testing user registration...")
    registration_data = {
        'username': 'testuser',
        'email': 'test@example.com',
        'password': 'password123',
        'full_name': 'Test User'
    }
    
    try:
        response = requests.post(f'{BASE_URL}/api/auth/register', 
                                json=registration_data)
        print(f"Status Code: {response.status_code}")
        if response.status_code == 201:
            print("✓ User registration successful")
            result = response.json()
            access_token = result.get('access_token')
            user_id = result.get('user', {}).get('id')
            print(f"User ID: {user_id}")
        else:
            print(f"✗ User registration failed: {response.text}")
            return
    except requests.exceptions.ConnectionError:
        print("✗ Could not connect to the API. Make sure the server is running.")
        return
    
    # Test user login
    print("\n2. Testing user login...")
    login_data = {
        'email': 'test@example.com',
        'password': 'password123'
    }
    
    try:
        response = requests.post(f'{BASE_URL}/api/auth/login', 
                                json=login_data)
        print(f"Status Code: {response.status_code}")
        if response.status_code == 200:
            print("✓ User login successful")
            result = response.json()
            access_token = result.get('access_token')
            print(f"Access Token: {access_token[:20]}...")
        else:
            print(f"✗ User login failed: {response.text}")
            return
    except requests.exceptions.ConnectionError:
        print("✗ Could not connect to the API.")
        return
    
    # Set up authorization header
    headers = {
        'Authorization': f'Bearer {access_token}'
    }
    
    # Test getting user profile
    print("\n3. Testing getting user profile...")
    try:
        response = requests.get(f'{BASE_URL}/api/auth/profile', 
                              headers=headers)
        print(f"Status Code: {response.status_code}")
        if response.status_code == 200:
            print("✓ Getting user profile successful")
        else:
            print(f"✗ Getting user profile failed: {response.text}")
    except requests.exceptions.ConnectionError:
        print("✗ Could not connect to the API.")
        return
    
    # Test creating a post (without image for simplicity)
    print("\n4. Testing creating a post...")
    # Note: This will fail because we're not providing an image
    # But it will test the endpoint structure
    try:
        response = requests.post(f'{BASE_URL}/api/posts', 
                              headers=headers)
        print(f"Status Code: {response.status_code}")
        if response.status_code == 400:
            print("✓ Post creation endpoint working (expected to fail without image)")
        else:
            print(f"✗ Unexpected response: {response.text}")
    except requests.exceptions.ConnectionError:
        print("✗ Could not connect to the API.")
        return
    
    # Test getting all posts
    print("\n5. Testing getting all posts...")
    try:
        response = requests.get(f'{BASE_URL}/api/posts', 
                              headers=headers)
        print(f"Status Code: {response.status_code}")
        if response.status_code == 200:
            print("✓ Getting all posts successful")
            result = response.json()
            posts = result.get('posts', [])
            print(f"Number of posts: {len(posts)}")
        else:
            print(f"✗ Getting all posts failed: {response.text}")
    except requests.exceptions.ConnectionError:
        print("✗ Could not connect to the API.")
        return
    
    # If there are posts, test liking a post
    if posts:
        post_id = posts[0].get('id')
        print(f"\n6. Testing liking a post (ID: {post_id})...")
        try:
            response = requests.post(f'{BASE_URL}/api/posts/{post_id}/like', 
                                  headers=headers)
            print(f"Status Code: {response.status_code}")
            if response.status_code == 201:
                print("✓ Liking post successful")
            elif response.status_code == 409:
                print("✓ Post already liked (this is expected)")
            else:
                print(f"✗ Liking post failed: {response.text}")
        except requests.exceptions.ConnectionError:
            print("✗ Could not connect to the API.")
            return
        
        # Test adding a comment to the post
        print(f"\n7. Testing adding a comment to post (ID: {post_id})...")
        comment_data = {
            'content': 'This is a test comment!'
        }
        try:
            response = requests.post(f'{BASE_URL}/api/posts/{post_id}/comments', 
                                  headers=headers,
                                  json=comment_data)
            print(f"Status Code: {response.status_code}")
            if response.status_code == 201:
                print("✓ Adding comment successful")
            else:
                print(f"✗ Adding comment failed: {response.text}")
        except requests.exceptions.ConnectionError:
            print("✗ Could not connect to the API.")
            return
    
    print("\nAPI testing completed!")

if __name__ == '__main__':
    test_api()