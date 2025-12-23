from marshmallow import Schema, fields, validate, validates_schema, ValidationError
from marshmallow_sqlalchemy import SQLAlchemyAutoSchema
import re
from app.models import User
from app.schemas import ma

class UserSchema(SQLAlchemyAutoSchema):
    """User schema for serialization and deserialization."""
    class Meta:
        model = User
        load_instance = True
        exclude = ('password_hash', 'posts', 'likes', 'comments')
    
    # Custom fields
    password = fields.String(load_only=True, required=True, validate=validate.Length(min=8))
    
    @validates_schema
    def validate_email(self, data, **kwargs):
        """Validate email format."""
        if 'email' in data:
            email = data['email']
            if not re.match(r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$', email):
                raise ValidationError("Invalid email format")

class UserRegistrationSchema(Schema):
    """Schema for user registration."""
    username = fields.String(required=True, validate=validate.Length(min=3, max=80))
    email = fields.Email(required=True)
    password = fields.String(required=True, validate=validate.Length(min=8))
    full_name = fields.String(validate=validate.Length(max=100))
    bio = fields.String(validate=validate.Length(max=500))

class UserLoginSchema(Schema):
    """Schema for user login."""
    email = fields.Email(required=True)
    password = fields.String(required=True)

class UserProfileSchema(Schema):
    """Schema for user profile."""
    username = fields.String(required=True)
    email = fields.Email(required=True)
    full_name = fields.String(validate=validate.Length(max=100))
    bio = fields.String(validate=validate.Length(max=500))
    profile_image_path = fields.String()

# Initialize schemas
user_schema = UserSchema()
users_schema = UserSchema(many=True)
user_registration_schema = UserRegistrationSchema()
user_login_schema = UserLoginSchema()
user_profile_schema = UserProfileSchema()