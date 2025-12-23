from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from app.models import db, User, Post, Comment
from app.schemas.comment import comment_schema, comments_schema, comment_create_schema, comment_update_schema

comments_bp = Blueprint('comments', __name__)

@comments_bp.route('/posts/<int:post_id>/comments', methods=['POST'])
@jwt_required()
def add_comment(post_id):
    """Add a comment to a post."""
    user_id = get_jwt_identity()
    user = User.get_by_id(user_id)
    
    if not user:
        return jsonify({'error': 'User not found'}), 404
    
    post = Post.get_by_id(post_id)
    
    if not post:
        return jsonify({'error': 'Post not found'}), 404
    
    data = request.get_json()
    
    if not data:
        return jsonify({'error': 'No data provided'}), 400
    
    # Validate data using schema
    errors = comment_create_schema.validate(data)
    if errors:
        return jsonify({'errors': errors}), 400
    
    # Create new comment
    try:
        comment = Comment(
            user_id=user.id,
            post_id=post.id,
            content=data['content']
        )
        comment.save()
        
        return jsonify({
            'message': 'Comment added successfully',
            'comment': comment.to_dict(include_user=True)
        }), 201
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@comments_bp.route('/posts/<int:post_id>/comments', methods=['GET'])
@jwt_required()
def get_post_comments(post_id):
    """Get all comments for a post."""
    post = Post.get_by_id(post_id)
    
    if not post:
        return jsonify({'error': 'Post not found'}), 404
    
    # Get pagination parameters
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', 20, type=int)
    
    # Get comments for this post
    comments = Comment.query.filter_by(post_id=post_id).order_by(Comment.created_at.desc()).paginate(
        page=page,
        per_page=per_page,
        error_out=False
    )
    
    # Serialize comments with user info
    result = comments_schema.dump(
        [comment.to_dict(include_user=True) for comment in comments.items]
    )
    
    return jsonify({
        'comments': result,
        'pagination': {
            'page': comments.page,
            'pages': comments.pages,
            'per_page': comments.per_page,
            'total': comments.total,
            'has_next': comments.has_next,
            'has_prev': comments.has_prev
        }
    }), 200

@comments_bp.route('/comments/<int:comment_id>', methods=['GET'])
@jwt_required()
def get_comment(comment_id):
    """Get a specific comment by ID."""
    comment = Comment.get_by_id(comment_id)
    
    if not comment:
        return jsonify({'error': 'Comment not found'}), 404
    
    return jsonify({
        'comment': comment.to_dict(include_user=True, include_post=True)
    }), 200

@comments_bp.route('/comments/<int:comment_id>', methods=['PUT'])
@jwt_required()
def update_comment(comment_id):
    """Update a comment."""
    user_id = get_jwt_identity()
    user = User.get_by_id(user_id)
    
    if not user:
        return jsonify({'error': 'User not found'}), 404
    
    comment = Comment.get_by_id(comment_id)
    
    if not comment:
        return jsonify({'error': 'Comment not found'}), 404
    
    # Check if the user is the owner of the comment
    if comment.user_id != user.id:
        return jsonify({'error': 'Unauthorized to update this comment'}), 403
    
    data = request.get_json()
    
    if not data:
        return jsonify({'error': 'No data provided'}), 400
    
    # Validate data using schema
    errors = comment_update_schema.validate(data)
    if errors:
        return jsonify({'errors': errors}), 400
    
    # Update comment content
    comment.content = data['content']
    
    try:
        comment.save()
        return jsonify({
            'message': 'Comment updated successfully',
            'comment': comment.to_dict(include_user=True)
        }), 200
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@comments_bp.route('/comments/<int:comment_id>', methods=['DELETE'])
@jwt_required()
def delete_comment(comment_id):
    """Delete a comment."""
    user_id = get_jwt_identity()
    user = User.get_by_id(user_id)
    
    if not user:
        return jsonify({'error': 'User not found'}), 404
    
    comment = Comment.get_by_id(comment_id)
    
    if not comment:
        return jsonify({'error': 'Comment not found'}), 404
    
    # Check if the user is the owner of the comment
    if comment.user_id != user.id:
        return jsonify({'error': 'Unauthorized to delete this comment'}), 403
    
    try:
        comment.delete()
        return jsonify({'message': 'Comment deleted successfully'}), 200
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@comments_bp.route('/user/<int:user_id>/comments', methods=['GET'])
@jwt_required()
def get_user_comments(user_id):
    """Get all comments by a specific user."""
    # Check if user exists
    user = User.get_by_id(user_id)
    if not user:
        return jsonify({'error': 'User not found'}), 404
    
    # Get pagination parameters
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', 20, type=int)
    
    # Get user's comments
    comments = Comment.query.filter_by(user_id=user_id).order_by(Comment.created_at.desc()).paginate(
        page=page,
        per_page=per_page,
        error_out=False
    )
    
    # Serialize comments with user and post info
    result = comments_schema.dump(
        [comment.to_dict(include_user=True, include_post=True) for comment in comments.items]
    )
    
    return jsonify({
        'comments': result,
        'pagination': {
            'page': comments.page,
            'pages': comments.pages,
            'per_page': comments.per_page,
            'total': comments.total,
            'has_next': comments.has_next,
            'has_prev': comments.has_prev
        }
    }), 200