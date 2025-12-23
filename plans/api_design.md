# Mini-Social Media API Design

## API Workflow

```mermaid
sequenceDiagram
    participant User
    participant API
    participant Database
    participant FileStorage

    User->>API: POST /api/auth/register (username, email, password)
    API->>Database: Create user record
    Database-->>API: User created
    API-->>User: Registration success

    User->>API: POST /api/auth/login (email, password)
    API->>Database: Verify credentials
    Database-->>API: User verified
    API-->>User: JWT token

    User->>API: POST /api/posts (image, caption, JWT token)
    API->>FileStorage: Save image
    FileStorage-->>API: Image saved with path
    API->>Database: Create post record
    Database-->>API: Post created
    API-->>User: Post created response

    User->>API: GET /api/posts (JWT token)
    API->>Database: Fetch all posts
    Database-->>API: Posts data
    API-->>User: Posts list

    User->>API: POST /api/posts/{id}/like (JWT token)
    API->>Database: Create like record
    Database-->>API: Like created
    API-->>User: Like success

    User->>API: POST /api/posts/{id}/comments (comment, JWT token)
    API->>Database: Create comment record
    Database-->>API: Comment created
    API-->>User: Comment success
```

## Database Relationships

```mermaid
erDiagram
    USER {
        int id PK
        string username UK
        string email UK
        string password_hash
        string full_name
        string bio
        string profile_image_path
        datetime created_at
        datetime updated_at
    }
    
    POST {
        int id PK
        int user_id FK
        string caption
        string image_path
        datetime created_at
        datetime updated_at
    }
    
    LIKE {
        int id PK
        int user_id FK
        int post_id FK
        datetime created_at
    }
    
    COMMENT {
        int id PK
        int user_id FK
        int post_id FK
        string content
        datetime created_at
        datetime updated_at
    }
    
    USER ||--o{ POST : "creates"
    USER ||--o{ LIKE : "creates"
    USER ||--o{ COMMENT : "creates"
    POST ||--o{ LIKE : "receives"
    POST ||--o{ COMMENT : "receives"
    
    USER {
        "Unique Fields"
        username
        email
    }
    
    POST {
        "Required Fields"
        user_id
        image_path
    }
    
    LIKE {
        "Composite Unique"
        user_id + post_id
    }
    
    COMMENT {
        "Required Fields"
        user_id
        post_id
        content
    }
```

## API Request/Response Examples

### User Registration
**Request:**
```json
POST /api/auth/register
{
    "username": "johndoe",
    "email": "john@example.com",
    "password": "password123",
    "full_name": "John Doe"
}
```

**Response:**
```json
{
    "message": "User registered successfully",
    "user": {
        "id": 1,
        "username": "johndoe",
        "email": "john@example.com",
        "full_name": "John Doe"
    }
}
```

### User Login
**Request:**
```json
POST /api/auth/login
{
    "email": "john@example.com",
    "password": "password123"
}
```

**Response:**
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

### Create Post
**Request:**
```json
POST /api/posts
Headers: {
    "Authorization": "Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..."
}
Form Data: {
    "caption": "Beautiful sunset today!",
    "image": (image file)
}
```

**Response:**
```json
{
    "message": "Post created successfully",
    "post": {
        "id": 1,
        "caption": "Beautiful sunset today!",
        "image_path": "/uploads/posts/image_123456.jpg",
        "created_at": "2023-01-01T12:00:00Z",
        "user": {
            "id": 1,
            "username": "johndoe"
        }
    }
}
```

### Get Posts
**Request:**
```json
GET /api/posts
Headers: {
    "Authorization": "Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..."
}
```

**Response:**
```json
{
    "posts": [
        {
            "id": 1,
            "caption": "Beautiful sunset today!",
            "image_path": "/uploads/posts/image_123456.jpg",
            "created_at": "2023-01-01T12:00:00Z",
            "user": {
                "id": 1,
                "username": "johndoe"
            },
            "likes_count": 5,
            "comments_count": 2
        },
        ...
    ]
}
```

### Like a Post
**Request:**
```json
POST /api/posts/1/like
Headers: {
    "Authorization": "Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..."
}
```

**Response:**
```json
{
    "message": "Post liked successfully"
}
```

### Add Comment
**Request:**
```json
POST /api/posts/1/comments
Headers: {
    "Authorization": "Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..."
}
Body: {
    "content": "Amazing photo!"
}
```

**Response:**
```json
{
    "message": "Comment added successfully",
    "comment": {
        "id": 1,
        "content": "Amazing photo!",
        "created_at": "2023-01-01T12:30:00Z",
        "user": {
            "id": 2,
            "username": "janedoe"
        }
    }
}