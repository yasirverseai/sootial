import re
import uuid
import os
from flask import current_app

def validate_email(email):
    """Validate email format."""
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None

def validate_password(password):
    """Validate password strength."""
    if len(password) < 8:
        return False
    return True

def allowed_file(filename):
    """Check if file extension is allowed."""
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in current_app.config['ALLOWED_EXTENSIONS']

def save_image(file, upload_folder=None):
    """Save uploaded image and return the file path."""
    if file and allowed_file(file.filename):
        # Generate unique filename
        filename = str(uuid.uuid4()) + '_' + file.filename
        
        # Use provided upload folder or default from app config
        if upload_folder is None:
            upload_folder = current_app.config['UPLOAD_FOLDER']
        
        # Ensure upload folder exists
        os.makedirs(upload_folder, exist_ok=True)
        
        # Save file
        file_path = os.path.join(upload_folder, filename)
        file.save(file_path)
        
        # Return relative path for database storage
        return os.path.join('uploads', filename)
    
    return None

def delete_file(file_path):
    """Delete a file from the filesystem."""
    try:
        # Convert relative path to absolute path
        if not os.path.isabs(file_path):
            file_path = os.path.join(current_app.root_path, 'static', file_path)
        
        if os.path.exists(file_path):
            os.remove(file_path)
            return True
    except Exception as e:
        print(f"Error deleting file {file_path}: {e}")
    
    return False

def paginate_query(query, page, per_page=10):
    """Paginate a SQLAlchemy query."""
    return query.paginate(
        page=page,
        per_page=per_page,
        error_out=False
    )