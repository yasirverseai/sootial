from app.models import db, BaseModel

class Like(BaseModel):
    """Like model for user likes on posts."""
    __tablename__ = 'likes'
    
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    post_id = db.Column(db.Integer, db.ForeignKey('posts.id'), nullable=False)
    
    # Create a composite unique constraint to prevent duplicate likes
    __table_args__ = (
        db.UniqueConstraint('user_id', 'post_id', name='unique_user_post_like'),
    )
    
    def __init__(self, user_id, post_id):
        self.user_id = user_id
        self.post_id = post_id
    
    def to_dict(self, include_user=False, include_post=False):
        """Convert like to dictionary with optional related data."""
        like_dict = super().to_dict()
        
        if include_user:
            like_dict['user'] = self.user.to_dict() if self.user else None
        
        if include_post:
            like_dict['post'] = self.post.to_dict() if self.post else None
        
        return like_dict
    
    def __repr__(self):
        return f'<Like by User {self.user_id} on Post {self.post_id}>'