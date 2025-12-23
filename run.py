import os
from app import create_app
from app.models import db, User, Post, Like, Comment

# Create the Flask application instance
app = create_app(os.getenv('FLASK_CONFIG') or 'default')

@app.shell_context_processor
def make_shell_context():
    """Register app and models to Flask shell context."""
    return dict(db=db, User=User, Post=Post, Like=Like, Comment=Comment)

if __name__ == '__main__':
    app.run(debug=True)