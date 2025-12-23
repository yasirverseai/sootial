# Mini-Social Media Backend API

A simple social media backend API built with Flask, allowing users to upload posts with images, and like and comment on other's posts.

## Features

- User registration and authentication with JWT
- Post creation with image upload
- View all posts (feed)
- Like/unlike posts
- Comment on posts
- User profiles
- Image storage in local filesystem

## Technology Stack

- Flask - Web framework
- Flask-JWT-Extended - JWT authentication
- Flask-SQLAlchemy - ORM for database operations
- Flask-Bcrypt - Password hashing
- Flask-Migrate - Database migrations
- Marshmallow - Data serialization and validation
- SQLite - Database
- Pillow - Image handling

## Project Structure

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
│   │   ├── helpers.py
│   │   ├── response_formatter.py
│   │   └── error_handlers.py
│   └── static/              # Static files
│       └── uploads/         # Uploaded images
├── migrations/              # Database migration files
├── tests/                   # Test files
├── requirements.txt         # Python dependencies
├── .env                     # Environment variables
├── .flaskenv                # Flask-specific environment variables
├── run.py                   # Application entry point
├── test_api.py              # Simple API test script
└── README.md               # This file
```

## Installation

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd sootial
   ```

2. Create a virtual environment:
   ```bash
   python -m venv venv
   ```

3. Activate the virtual environment:
   - On Windows:
     ```bash
     venv\Scripts\activate
     ```
   - On macOS/Linux:
     ```bash
     source venv/bin/activate
     ```

4. Install the dependencies:
   ```bash
   pip install -r requirements.txt
   ```

5. Set up environment variables:
   - Copy the example environment variables:
     ```bash
     cp .env.example .env
     ```
   - Edit the `.env` file with your preferred settings.

## Running the Application

1. Initialize the database:
   ```bash
   flask db init
   flask db migrate -m "Initial migration"
   flask db upgrade
   ```

2. Run the application:
   ```bash
   flask run
   ```

   The application will be available at `http://localhost:5000`.

## API Documentation

For detailed API documentation, including all endpoints and example requests/responses, see [API_DOCUMENTATION.md](API_DOCUMENTATION.md).

## Testing the API

A simple test script is provided to verify that the API endpoints are working correctly:

```bash
python test_api.py
```

This script will:
1. Register a new user
2. Log in the user
3. Get the user's profile
4. Attempt to create a post (will fail without an image, but tests the endpoint)
5. Get all posts
6. Like a post (if posts exist)
7. Add a comment to a post (if posts exist)

## Manual Testing with curl

Here are some example curl commands to test the API:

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

### Create a post (replace YOUR_JWT_TOKEN with the token from login)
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
```

## Contributing

This is a school project and is not intended for production use. However, if you'd like to contribute, please follow these steps:

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Commit your changes
5. Push to the branch
6. Create a pull request

## License

This project is for educational purposes only.