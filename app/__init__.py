from flask import Flask
from flask_jwt_extended import JWTManager
from flask_bcrypt import Bcrypt
from flask_migrate import Migrate
from flask_marshmallow import Marshmallow
from app.config import config
from app.models import db
from app.utils.error_handlers import register_error_handlers
import os

# Initialize extensions
jwt = JWTManager()
bcrypt = Bcrypt()
migrate = Migrate()
ma = Marshmallow()

def create_app(config_name='default'):
    """Create and configure an instance of the Flask application."""
    app = Flask(__name__)
    app.config.from_object(config[config_name])
    
    # Initialize extensions with app
    db.init_app(app)
    jwt.init_app(app)
    bcrypt.init_app(app)
    migrate.init_app(app, db)
    ma.init_app(app)
    
    # Create upload folder if it doesn't exist
    os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
    
    # Register blueprints
    from app.routes.auth import auth_bp
    from app.routes.posts import posts_bp
    from app.routes.likes import likes_bp
    from app.routes.comments import comments_bp
    
    app.register_blueprint(auth_bp, url_prefix='/api/auth')
    app.register_blueprint(posts_bp, url_prefix='/api/posts')
    app.register_blueprint(likes_bp, url_prefix='/api')
    app.register_blueprint(comments_bp, url_prefix='/api')
    
    # Register error handlers
    register_error_handlers(app)
    
    return app