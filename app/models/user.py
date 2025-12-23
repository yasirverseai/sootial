from flask_bcrypt import generate_password_hash, check_password_hash
from app.models import db, BaseModel

class User(BaseModel):
    """User model for authentication and profile information."""
    __tablename__ = 'users'
    
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(128), nullable=False)
    full_name = db.Column(db.String(100))
    bio = db.Column(db.Text)
    profile_image_path = db.Column(db.String(255))
    
    # Relationships
    posts = db.relationship('Post', backref='user', lazy='dynamic', cascade='all, delete-orphan')
    likes = db.relationship('Like', backref='user', lazy='dynamic', cascade='all, delete-orphan')
    comments = db.relationship('Comment', backref='user', lazy='dynamic', cascade='all, delete-orphan')
    
    def __init__(self, username, email, password, full_name=None, bio=None):
        self.username = username
        self.email = email
        self.set_password(password)
        self.full_name = full_name
        self.bio = bio
    
    def set_password(self, password):
        """Set password hash from plain text password."""
        self.password_hash = generate_password_hash(password).decode('utf-8')
    
    def check_password(self, password):
        """Check if provided password matches the stored hash."""
        return check_password_hash(self.password_hash, password)
    
    def to_dict(self, include_private=False):
        """Convert user to dictionary, optionally including private fields."""
        user_dict = super().to_dict()
        if not include_private:
            user_dict.pop('password_hash', None)
        return user_dict
    
    def __repr__(self):
        return f'<User {self.username}>'