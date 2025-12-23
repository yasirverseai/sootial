from marshmallow import Schema, fields, validate
from marshmallow_sqlalchemy import SQLAlchemyAutoSchema
from app.models import Post
from app.schemas import ma

class PostSchema(SQLAlchemyAutoSchema):
    """Post schema for serialization and deserialization."""
    class Meta:
        model = Post
        load_instance = True
        include_fk = True
    
    # Custom fields
    user = fields.Nested('UserSchema', exclude=('password_hash', 'posts', 'likes', 'comments'))
    likes_count = fields.Method('get_likes_count')
    comments_count = fields.Method('get_comments_count')
    
    def get_likes_count(self, obj):
        """Get the count of likes for this post."""
        return obj.likes.count() if obj.likes else 0
    
    def get_comments_count(self, obj):
        """Get the count of comments for this post."""
        return obj.comments.count() if obj.comments else 0

class PostCreateSchema(Schema):
    """Schema for creating a post."""
    caption = fields.String(validate=validate.Length(max=500))
    image = fields.Field(required=True)  # This will be handled separately for file uploads

class PostUpdateSchema(Schema):
    """Schema for updating a post."""
    caption = fields.String(validate=validate.Length(max=500))

# Initialize schemas
post_schema = PostSchema()
posts_schema = PostSchema(many=True)
post_create_schema = PostCreateSchema()
post_update_schema = PostUpdateSchema()