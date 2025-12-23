# Mini-Social Media API Project Structure

## Directory Structure

```
sootial/
├── app/
│   ├── __init__.py          # Flask app factory
│   ├── config.py            # Configuration settings
│   ├── models/              # Database models
│   │   ├── __init__.py
│   │   ├── user.py
│   │   ├── post.py
│   │   ├── like.py
│   │   └── comment.py
│   ├── schemas/             # Marshmallow schemas
│   │   ├── __init__.py
│   │   ├── user.py
│   │   ├── post.py
│   │   ├── like.py
│   │   └── comment.py
│   ├── routes/              # API routes
│   │   ├── __init__.py
│   │   ├── auth.py          # Authentication routes
│   │   ├── posts.py         # Post-related routes
│   │   ├── likes.py         # Like-related routes
│   │   └── comments.py      # Comment-related routes
│   ├── utils/               # Utility functions
│   │   ├── __init__.py
│   │   └── helpers.py
│   └── static/              # Static files
│       └── uploads/         # Uploaded images
├── migrations/              # Database migration files
├── tests/                   # Test files
├── requirements.txt         # Python dependencies
├── .env                     # Environment variables
├── .flaskenv                # Flask-specific environment variables
├── run.py                   # Application entry point
└── README.md               # Project documentation
```

## Database Schema

### Users Table
- id (Primary Key)
- username (Unique, Not Null)
- email (Unique, Not Null)
- password_hash (Not Null)
- full_name
- bio
- profile_image_path
- created_at (Timestamp)
- updated_at (Timestamp)

### Posts Table
- id (Primary Key)
- user_id (Foreign Key to Users)
- caption
- image_path (Not Null)
- created_at (Timestamp)
- updated_at (Timestamp)

### Likes Table
- id (Primary Key)
- user_id (Foreign Key to Users)
- post_id (Foreign Key to Posts)
- created_at (Timestamp)
- (Composite Unique Constraint on user_id and post_id)

### Comments Table
- id (Primary Key)
- user_id (Foreign Key to Users)
- post_id (Foreign Key to Posts)
- content (Not Null)
- created_at (Timestamp)
- updated_at (Timestamp)

## API Endpoints

### Authentication Endpoints
- `POST /api/auth/register` - User registration
- `POST /api/auth/login` - User login (returns JWT token)

### Post Endpoints
- `POST /api/posts` - Create a new post (with image upload)
- `GET /api/posts` - Get all posts (feed)
- `GET /api/posts/<int:post_id>` - Get a specific post
- `PUT /api/posts/<int:post_id>` - Update a post (only caption)
- `DELETE /api/posts/<int:post_id>` - Delete a post

### Like Endpoints
- `POST /api/posts/<int:post_id>/like` - Like a post
- `DELETE /api/posts/<int:post_id>/like` - Unlike a post
- `GET /api/posts/<int:post_id>/likes` - Get all likes for a post

### Comment Endpoints
- `POST /api/posts/<int:post_id>/comments` - Add a comment to a post
- `GET /api/posts/<int:post_id>/comments` - Get all comments for a post
- `PUT /api/comments/<int:comment_id>` - Update a comment
- `DELETE /api/comments/<int:comment_id>` - Delete a comment

### User Endpoints
- `GET /api/users/<int:user_id>` - Get user profile
- `GET /api/users/<int:user_id>/posts` - Get all posts by a user
- `PUT /api/users/profile` - Update user profile

## Technology Stack
- Flask: Web framework
- Flask-JWT-Extended: JWT authentication
- Flask-SQLAlchemy: ORM for database operations
- Flask-Bcrypt: Password hashing
- Flask-Migrate: Database migrations
- Marshmallow: Data serialization and validation
- SQLite: Database
- Werkzeug: For handling file uploads