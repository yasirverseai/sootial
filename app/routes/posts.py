from flask import Blueprint, request, jsonify, current_app
from flask_jwt_extended import jwt_required, get_jwt_identity
from werkzeug.datastructures import FileStorage
from app.models import db, User, Post
from app.utils.helpers import save_image, delete_file
from app.schemas.post import post_schema, posts_schema, post_update_schema
from app.schemas.user import user_schema

posts_bp = Blueprint('posts', __name__)

@posts_bp.route('', methods=['POST'])
@jwt_required()
def create_post():
    """Create a new post with image upload."""
    user_id = get_jwt_identity()
    user = User.get_by_id(user_id)
    
    if not user:
        return jsonify({'error': 'User not found'}), 404
    
    # Check if the post request contains the file part
    if 'image' not in request.files:
        return jsonify({'error': 'No image file provided'}), 400
    
    file = request.files['image']
    
    # If user does not select file, browser submits an empty part without filename
    if file.filename == '':
        return jsonify({'error': 'No selected file'}), 400
    
    # Get caption from form data
    caption = request.form.get('caption', '')
    
    # Save the image and get the file path
    image_path = save_image(file)
    
    if not image_path:
        return jsonify({'error': 'Invalid file type'}), 400
    
    # Create new post
    try:
        post = Post(
            user_id=user.id,
            caption=caption,
            image_path=image_path
        )
        post.save()
        
        return jsonify({
            'message': 'Post created successfully',
            'post': post.to_dict(include_user=True)
        }), 201
    
    except Exception as e:
        # If there's an error, delete the uploaded file
        delete_file(image_path)
        return jsonify({'error': str(e)}), 500

@posts_bp.route('', methods=['GET'])
@jwt_required()
def get_posts():
    """Get all posts (feed)."""
    # Get pagination parameters
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', 10, type=int)
    
    # Get all posts ordered by creation date (newest first)
    posts = Post.query.order_by(Post.created_at.desc()).paginate(
        page=page,
        per_page=per_page,
        error_out=False
    )
    
    # Serialize posts with user info and counts
    result = posts_schema.dump(
        [post.to_dict(include_user=True, include_likes_count=True, include_comments_count=True) 
         for post in posts.items]
    )
    
    return jsonify({
        'posts': result,
        'pagination': {
            'page': posts.page,
            'pages': posts.pages,
            'per_page': posts.per_page,
            'total': posts.total,
            'has_next': posts.has_next,
            'has_prev': posts.has_prev
        }
    }), 200

@posts_bp.route('/<int:post_id>', methods=['GET'])
@jwt_required()
def get_post(post_id):
    """Get a specific post by ID."""
    post = Post.get_by_id(post_id)
    
    if not post:
        return jsonify({'error': 'Post not found'}), 404
    
    return jsonify({
        'post': post.to_dict(include_user=True, include_likes_count=True, include_comments_count=True)
    }), 200

@posts_bp.route('/<int:post_id>', methods=['PUT'])
@jwt_required()
def update_post(post_id):
    """Update a post (only caption can be updated)."""
    user_id = get_jwt_identity()
    user = User.get_by_id(user_id)
    
    if not user:
        return jsonify({'error': 'User not found'}), 404
    
    post = Post.get_by_id(post_id)
    
    if not post:
        return jsonify({'error': 'Post not found'}), 404
    
    # Check if the user is the owner of the post
    if post.user_id != user.id:
        return jsonify({'error': 'Unauthorized to update this post'}), 403
    
    data = request.get_json()
    
    if not data:
        return jsonify({'error': 'No data provided'}), 400
    
    # Validate data using schema
    errors = post_update_schema.validate(data)
    if errors:
        return jsonify({'errors': errors}), 400
    
    # Update caption
    if 'caption' in data:
        post.caption = data['caption']
    
    try:
        post.save()
        return jsonify({
            'message': 'Post updated successfully',
            'post': post.to_dict(include_user=True)
        }), 200
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@posts_bp.route('/<int:post_id>', methods=['DELETE'])
@jwt_required()
def delete_post(post_id):
    """Delete a post."""
    user_id = get_jwt_identity()
    user = User.get_by_id(user_id)
    
    if not user:
        return jsonify({'error': 'User not found'}), 404
    
    post = Post.get_by_id(post_id)
    
    if not post:
        return jsonify({'error': 'Post not found'}), 404
    
    # Check if the user is the owner of the post
    if post.user_id != user.id:
        return jsonify({'error': 'Unauthorized to delete this post'}), 403
    
    # Get image path before deleting post
    image_path = post.image_path
    
    try:
        # Delete the post (this will also delete related likes and comments due to cascade)
        post.delete()
        
        # Delete the image file
        delete_file(image_path)
        
        return jsonify({'message': 'Post deleted successfully'}), 200
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@posts_bp.route('/user/<int:user_id>', methods=['GET'])
@jwt_required()
def get_user_posts(user_id):
    """Get all posts by a specific user."""
    # Get pagination parameters
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', 10, type=int)
    
    # Check if user exists
    user = User.get_by_id(user_id)
    if not user:
        return jsonify({'error': 'User not found'}), 404
    
    # Get user's posts ordered by creation date (newest first)
    posts = Post.query.filter_by(user_id=user_id).order_by(Post.created_at.desc()).paginate(
        page=page,
        per_page=per_page,
        error_out=False
    )
    
    # Serialize posts with user info and counts
    result = posts_schema.dump(
        [post.to_dict(include_user=True, include_likes_count=True, include_comments_count=True) 
         for post in posts.items]
    )
    
    return jsonify({
        'posts': result,
        'user': user_schema.dump(user),
        'pagination': {
            'page': posts.page,
            'pages': posts.pages,
            'per_page': posts.per_page,
            'total': posts.total,
            'has_next': posts.has_next,
            'has_prev': posts.has_prev
        }
    }), 200