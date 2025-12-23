from marshmallow import Schema, fields
from marshmallow_sqlalchemy import SQLAlchemyAutoSchema
from app.models import Like
from app.schemas import ma

class LikeSchema(SQLAlchemyAutoSchema):
    """Like schema for serialization and deserialization."""
    class Meta:
        model = Like
        load_instance = True
        include_fk = True
    
    # Custom fields
    user = fields.Nested('UserSchema', exclude=('password_hash', 'posts', 'likes', 'comments'))
    post = fields.Nested('PostSchema')

class LikeCreateSchema(Schema):
    """Schema for creating a like."""
    post_id = fields.Integer(required=True)

# Initialize schemas
like_schema = LikeSchema()
likes_schema = LikeSchema(many=True)
like_create_schema = LikeCreateSchema()