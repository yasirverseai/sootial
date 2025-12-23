from marshmallow import Schema, fields, validate
from marshmallow_sqlalchemy import SQLAlchemyAutoSchema
from app.models import Comment
from app.schemas import ma

class CommentSchema(SQLAlchemyAutoSchema):
    """Comment schema for serialization and deserialization."""
    class Meta:
        model = Comment
        load_instance = True
        include_fk = True
    
    # Custom fields
    user = fields.Nested('UserSchema', exclude=('password_hash', 'posts', 'likes', 'comments'))
    post = fields.Nested('PostSchema')

class CommentCreateSchema(Schema):
    """Schema for creating a comment."""
    content = fields.String(required=True, validate=validate.Length(min=1, max=1000))

class CommentUpdateSchema(Schema):
    """Schema for updating a comment."""
    content = fields.String(required=True, validate=validate.Length(min=1, max=1000))

# Initialize schemas
comment_schema = CommentSchema()
comments_schema = CommentSchema(many=True)
comment_create_schema = CommentCreateSchema()
comment_update_schema = CommentUpdateSchema()