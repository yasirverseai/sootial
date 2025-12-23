from app.models import db, BaseModel

class Comment(BaseModel):
    """Comment model for user comments on posts."""
    __tablename__ = 'comments'
    
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    post_id = db.Column(db.Integer, db.ForeignKey('posts.id'), nullable=False)
    content = db.Column(db.Text, nullable=False)
    
    def __init__(self, user_id, post_id, content):
        self.user_id = user_id
        self.post_id = post_id
        self.content = content
    
    def to_dict(self, include_user=False, include_post=False):
        """Convert comment to dictionary with optional related data."""
        comment_dict = super().to_dict()
        
        if include_user:
            comment_dict['user'] = self.user.to_dict() if self.user else None
        
        if include_post:
            comment_dict['post'] = self.post.to_dict() if self.post else None
        
        return comment_dict
    
    def __repr__(self):
        return f'<Comment by User {self.user_id} on Post {self.post_id}>'