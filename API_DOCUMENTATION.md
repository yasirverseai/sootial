# Mini-Social Media API Documentation

## Base URL
```
http://localhost:5000
```

## Authentication
All API endpoints (except for registration and login) require JWT authentication. Include the JWT token in the Authorization header:
```
Authorization: Bearer <your_jwt_token>
```

## Endpoints

### Authentication Endpoints

#### Register User
- **URL:** `/api/auth/register`
- **Method:** `POST`
- **Description:** Register a new user
- **Request Body:**
  ```json
  {
    "username": "johndoe",
    "email": "john@example.com",
    "password": "password123",
    "full_name": "John Doe"
  }
  ```
- **Success Response (201):**
  ```json
  {
    "message": "User registered successfully",
    "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
    "user": {
      "id": 1,
      "username": "johndoe",
      "email": "john@example.com",
      "full_name": "John Doe",
      "bio": null,
      "profile_image_path": null,
      "created_at": "2023-01-01T12:00:00.000000",
      "updated_at": "2023-01-01T12:00:00.000000"
    }
  }
  ```
- **Error Response (400):**
  ```json
  {
    "error": "Email is required"
  }
  ```

#### Login User
- **URL:** `/api/auth/login`
- **Method:** `POST`
- **Description:** Login a user and get JWT token
- **Request Body:**
  ```json
  {
    "email": "john@example.com",
    "password": "password123"
  }
  ```
- **Success Response (200):**
  ```json
  {
    "message": "Login successful",
    "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
    "user": {
      "id": 1,
      "username": "johndoe",
      "email": "john@example.com"
    }
  }
  ```
- **Error Response (401):**
  ```json
  {
    "error": "Invalid email or password"
  }
  ```

#### Get User Profile
- **URL:** `/api/auth/profile`
- **Method:** `GET`
- **Description:** Get current user profile
- **Headers:** `Authorization: Bearer <token>`
- **Success Response (200):**
  ```json
  {
    "user": {
      "id": 1,
      "username": "johndoe",
      "email": "john@example.com",
      "full_name": "John Doe",
      "bio": "I love photography!",
      "profile_image_path": "/uploads/profiles/image_123456.jpg",
      "created_at": "2023-01-01T12:00:00.000000",
      "updated_at": "2023-01-01T12:00:00.000000"
    }
  }
  ```

#### Update User Profile
- **URL:** `/api/auth/profile`
- **Method:** `PUT`
- **Description:** Update current user profile
- **Headers:** `Authorization: Bearer <token>`
- **Request Body:**
  ```json
  {
    "full_name": "John Smith",
    "bio": "I love photography and traveling!",
    "username": "johnsmith"
  }
  ```
- **Success Response (200):**
  ```json
  {
    "message": "Profile updated successfully",
    "user": {
      "id": 1,
      "username": "johnsmith",
      "email": "john@example.com",
      "full_name": "John Smith",
      "bio": "I love photography and traveling!",
      "profile_image_path": "/uploads/profiles/image_123456.jpg",
      "created_at": "2023-01-01T12:00:00.000000",
      "updated_at": "2023-01-01T12:30:00.000000"
    }
  }
  ```

### Post Endpoints

#### Create Post
- **URL:** `/api/posts`
- **Method:** `POST`
- **Description:** Create a new post with image
- **Headers:** `Authorization: Bearer <token>`
- **Request Body:** Form data with image file and caption
  ```
  image: <image_file>
  caption: "Beautiful sunset today!"
  ```
- **Success Response (201):**
  ```json
  {
    "message": "Post created successfully",
    "post": {
      "id": 1,
      "caption": "Beautiful sunset today!",
      "image_path": "/uploads/image_123456.jpg",
      "created_at": "2023-01-01T12:00:00.000000",
      "updated_at": "2023-01-01T12:00:00.000000",
      "user": {
        "id": 1,
        "username": "johndoe"
      }
    }
  }
  ```

#### Get All Posts (Feed)
- **URL:** `/api/posts`
- **Method:** `GET`
- **Description:** Get all posts with pagination
- **Headers:** `Authorization: Bearer <token>`
- **Query Parameters:**
  - `page` (optional): Page number (default: 1)
  - `per_page` (optional): Number of posts per page (default: 10)
- **Success Response (200):**
  ```json
  {
    "posts": [
      {
        "id": 1,
        "caption": "Beautiful sunset today!",
        "image_path": "/uploads/image_123456.jpg",
        "created_at": "2023-01-01T12:00:00.000000",
        "updated_at": "2023-01-01T12:00:00.000000",
        "user": {
          "id": 1,
          "username": "johndoe"
        },
        "likes_count": 5,
        "comments_count": 2
      }
    ],
    "pagination": {
      "page": 1,
      "pages": 5,
      "per_page": 10,
      "total": 50,
      "has_next": true,
      "has_prev": false
    }
  }
  ```

#### Get Single Post
- **URL:** `/api/posts/{post_id}`
- **Method:** `GET`
- **Description:** Get a specific post by ID
- **Headers:** `Authorization: Bearer <token>`
- **Success Response (200):**
  ```json
  {
    "post": {
      "id": 1,
      "caption": "Beautiful sunset today!",
      "image_path": "/uploads/image_123456.jpg",
      "created_at": "2023-01-01T12:00:00.000000",
      "updated_at": "2023-01-01T12:00:00.000000",
      "user": {
        "id": 1,
        "username": "johndoe"
      },
      "likes_count": 5,
      "comments_count": 2
    }
  }
  ```

#### Update Post
- **URL:** `/api/posts/{post_id}`
- **Method:** `PUT`
- **Description:** Update a post (only caption can be updated)
- **Headers:** `Authorization: Bearer <token>`
- **Request Body:**
  ```json
  {
    "caption": "Updated caption: Beautiful sunset today!"
  }
  ```
- **Success Response (200):**
  ```json
  {
    "message": "Post updated successfully",
    "post": {
      "id": 1,
      "caption": "Updated caption: Beautiful sunset today!",
      "image_path": "/uploads/image_123456.jpg",
      "created_at": "2023-01-01T12:00:00.000000",
      "updated_at": "2023-01-01T12:30:00.000000",
      "user": {
        "id": 1,
        "username": "johndoe"
      }
    }
  }
  ```

#### Delete Post
- **URL:** `/api/posts/{post_id}`
- **Method:** `DELETE`
- **Description:** Delete a post
- **Headers:** `Authorization: Bearer <token>`
- **Success Response (200):**
  ```json
  {
    "message": "Post deleted successfully"
  }
  ```

#### Get User's Posts
- **URL:** `/api/posts/user/{user_id}`
- **Method:** `GET`
- **Description:** Get all posts by a specific user
- **Headers:** `Authorization: Bearer <token>`
- **Query Parameters:**
  - `page` (optional): Page number (default: 1)
  - `per_page` (optional): Number of posts per page (default: 10)
- **Success Response (200):**
  ```json
  {
    "posts": [
      {
        "id": 1,
        "caption": "Beautiful sunset today!",
        "image_path": "/uploads/image_123456.jpg",
        "created_at": "2023-01-01T12:00:00.000000",
        "updated_at": "2023-01-01T12:00:00.000000",
        "user": {
          "id": 1,
          "username": "johndoe"
        },
        "likes_count": 5,
        "comments_count": 2
      }
    ],
    "user": {
      "id": 1,
      "username": "johndoe",
      "email": "john@example.com",
      "full_name": "John Doe"
    },
    "pagination": {
      "page": 1,
      "pages": 2,
      "per_page": 10,
      "total": 15,
      "has_next": true,
      "has_prev": false
    }
  }
  ```

### Like Endpoints

#### Like a Post
- **URL:** `/api/posts/{post_id}/like`
- **Method:** `POST`
- **Description:** Like a post
- **Headers:** `Authorization: Bearer <token>`
- **Success Response (201):**
  ```json
  {
    "message": "Post liked successfully",
    "like": {
      "id": 1,
      "user_id": 1,
      "post_id": 1,
      "created_at": "2023-01-01T12:30:00.000000"
    }
  }
  ```

#### Unlike a Post
- **URL:** `/api/posts/{post_id}/like`
- **Method:** `DELETE`
- **Description:** Unlike a post
- **Headers:** `Authorization: Bearer <token>`
- **Success Response (200):**
  ```json
  {
    "message": "Post unliked successfully"
  }
  ```

#### Get Post Likes
- **URL:** `/api/posts/{post_id}/likes`
- **Method:** `GET`
- **Description:** Get all likes for a post
- **Headers:** `Authorization: Bearer <token>`
- **Query Parameters:**
  - `page` (optional): Page number (default: 1)
  - `per_page` (optional): Number of likes per page (default: 20)
- **Success Response (200):**
  ```json
  {
    "likes": [
      {
        "id": 1,
        "user_id": 1,
        "post_id": 1,
        "created_at": "2023-01-01T12:30:00.000000",
        "user": {
          "id": 1,
          "username": "johndoe"
        }
      }
    ],
    "pagination": {
      "page": 1,
      "pages": 1,
      "per_page": 20,
      "total": 5,
      "has_next": false,
      "has_prev": false
    }
  }
  ```

#### Check if User Liked a Post
- **URL:** `/api/posts/{post_id}/liked`
- **Method:** `GET`
- **Description:** Check if the current user has liked a specific post
- **Headers:** `Authorization: Bearer <token>`
- **Success Response (200):**
  ```json
  {
    "liked": true
  }
  ```

### Comment Endpoints

#### Add Comment to Post
- **URL:** `/api/posts/{post_id}/comments`
- **Method:** `POST`
- **Description:** Add a comment to a post
- **Headers:** `Authorization: Bearer <token>`
- **Request Body:**
  ```json
  {
    "content": "Amazing photo!"
  }
  ```
- **Success Response (201):**
  ```json
  {
    "message": "Comment added successfully",
    "comment": {
      "id": 1,
      "content": "Amazing photo!",
      "created_at": "2023-01-01T12:30:00.000000",
      "updated_at": "2023-01-01T12:30:00.000000",
      "user": {
        "id": 2,
        "username": "janedoe"
      }
    }
  }
  ```

#### Get Post Comments
- **URL:** `/api/posts/{post_id}/comments`
- **Method:** `GET`
- **Description:** Get all comments for a post
- **Headers:** `Authorization: Bearer <token>`
- **Query Parameters:**
  - `page` (optional): Page number (default: 1)
  - `per_page` (optional): Number of comments per page (default: 20)
- **Success Response (200):**
  ```json
  {
    "comments": [
      {
        "id": 1,
        "content": "Amazing photo!",
        "created_at": "2023-01-01T12:30:00.000000",
        "updated_at": "2023-01-01T12:30:00.000000",
        "user": {
          "id": 2,
          "username": "janedoe"
        }
      }
    ],
    "pagination": {
      "page": 1,
      "pages": 1,
      "per_page": 20,
      "total": 2,
      "has_next": false,
      "has_prev": false
    }
  }
  ```

#### Get Single Comment
- **URL:** `/api/comments/{comment_id}`
- **Method:** `GET`
- **Description:** Get a specific comment by ID
- **Headers:** `Authorization: Bearer <token>`
- **Success Response (200):**
  ```json
  {
    "comment": {
      "id": 1,
      "content": "Amazing photo!",
      "created_at": "2023-01-01T12:30:00.000000",
      "updated_at": "2023-01-01T12:30:00.000000",
      "user": {
        "id": 2,
        "username": "janedoe"
      },
      "post": {
        "id": 1,
        "caption": "Beautiful sunset today!",
        "image_path": "/uploads/image_123456.jpg"
      }
    }
  }
  ```

#### Update Comment
- **URL:** `/api/comments/{comment_id}`
- **Method:** `PUT`
- **Description:** Update a comment
- **Headers:** `Authorization: Bearer <token>`
- **Request Body:**
  ```json
  {
    "content": "Updated comment: Really amazing photo!"
  }
  ```
- **Success Response (200):**
  ```json
  {
    "message": "Comment updated successfully",
    "comment": {
      "id": 1,
      "content": "Updated comment: Really amazing photo!",
      "created_at": "2023-01-01T12:30:00.000000",
      "updated_at": "2023-01-01T12:45:00.000000",
      "user": {
        "id": 2,
        "username": "janedoe"
      }
    }
  }
  ```

#### Delete Comment
- **URL:** `/api/comments/{comment_id}`
- **Method:** `DELETE`
- **Description:** Delete a comment
- **Headers:** `Authorization: Bearer <token>`
- **Success Response (200):**
  ```json
  {
    "message": "Comment deleted successfully"
  }
  ```

#### Get User's Comments
- **URL:** `/api/user/{user_id}/comments`
- **Method:** `GET`
- **Description:** Get all comments by a specific user
- **Headers:** `Authorization: Bearer <token>`
- **Query Parameters:**
  - `page` (optional): Page number (default: 1)
  - `per_page` (optional): Number of comments per page (default: 20)
- **Success Response (200):**
  ```json
  {
    "comments": [
      {
        "id": 1,
        "content": "Amazing photo!",
        "created_at": "2023-01-01T12:30:00.000000",
        "updated_at": "2023-01-01T12:30:00.000000",
        "user": {
          "id": 2,
          "username": "janedoe"
        },
        "post": {
          "id": 1,
          "caption": "Beautiful sunset today!",
          "image_path": "/uploads/image_123456.jpg"
        }
      }
    ],
    "pagination": {
      "page": 1,
      "pages": 1,
      "per_page": 20,
      "total": 5,
      "has_next": false,
      "has_prev": false
    }
  }
  ```

## Error Responses

All error responses follow this format:
```json
{
  "error": "Error message"
}
```

For validation errors:
```json
{
  "error": "Validation error",
  "errors": {
    "field_name": ["Error message for field"]
  }
}
```

## Testing with curl

### Register a user
```bash
curl -X POST http://localhost:5000/api/auth/register \
  -H "Content-Type: application/json" \
  -d '{"username": "johndoe", "email": "john@example.com", "password": "password123", "full_name": "John Doe"}'
```

### Login
```bash
curl -X POST http://localhost:5000/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{"email": "john@example.com", "password": "password123"}'
```

### Create a post
```bash
curl -X POST http://localhost:5000/api/posts \
  -H "Authorization: Bearer YOUR_JWT_TOKEN" \
  -F "image=@/path/to/your/image.jpg" \
  -F "caption=Beautiful sunset today!"
```

### Get all posts
```bash
curl -X GET http://localhost:5000/api/posts \
  -H "Authorization: Bearer YOUR_JWT_TOKEN"
```

### Like a post
```bash
curl -X POST http://localhost:5000/api/posts/1/like \
  -H "Authorization: Bearer YOUR_JWT_TOKEN"
```

### Add a comment
```bash
curl -X POST http://localhost:5000/api/posts/1/comments \
  -H "Authorization: Bearer YOUR_JWT_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"content": "Amazing photo!"}'