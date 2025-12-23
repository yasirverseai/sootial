from flask_marshmallow import Marshmallow

# Initialize Marshmallow
ma = Marshmallow()

# Import schemas here to avoid circular imports
from app.schemas.user import UserSchema
from app.schemas.post import PostSchema
from app.schemas.like import LikeSchema
from app.schemas.comment import CommentSchema