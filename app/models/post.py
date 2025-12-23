from app.models import db, BaseModel

class Post(BaseModel):
    """Post model for user posts with images and captions."""
    __tablename__ = 'posts'
    
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    caption = db.Column(db.Text)
    image_path = db.Column(db.String(255), nullable=False)
    
    # Relationships
    likes = db.relationship('Like', backref='post', lazy='dynamic', cascade='all, delete-orphan')
    comments = db.relationship('Comment', backref='post', lazy='dynamic', cascade='all, delete-orphan')
    
    def __init__(self, user_id, caption, image_path):
        self.user_id = user_id
        self.caption = caption
        self.image_path = image_path
    
    def to_dict(self, include_user=False, include_likes_count=False, include_comments_count=False):
        """Convert post to dictionary with optional related data."""
        post_dict = super().to_dict()
        
        if include_user:
            post_dict['user'] = self.user.to_dict() if self.user else None
        
        if include_likes_count:
            post_dict['likes_count'] = self.likes.count()
        
        if include_comments_count:
            post_dict['comments_count'] = self.comments.count()
        
        return post_dict
    
    def __repr__(self):
        return f'<Post {self.id} by User {self.user_id}>'