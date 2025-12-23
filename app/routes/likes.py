from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from app.models import db, User, Post, Like
from app.schemas.like import like_schema, likes_schema

likes_bp = Blueprint('likes', __name__)

@likes_bp.route('/posts/<int:post_id>/like', methods=['POST'])
@jwt_required()
def like_post(post_id):
    """Like a post."""
    user_id = get_jwt_identity()
    user = User.get_by_id(user_id)
    
    if not user:
        return jsonify({'error': 'User not found'}), 404
    
    post = Post.get_by_id(post_id)
    
    if not post:
        return jsonify({'error': 'Post not found'}), 404
    
    # Check if the user has already liked this post
    existing_like = Like.query.filter_by(user_id=user.id, post_id=post.id).first()
    
    if existing_like:
        return jsonify({'error': 'You have already liked this post'}), 409
    
    # Create new like
    try:
        like = Like(user_id=user.id, post_id=post.id)
        like.save()
        
        return jsonify({
            'message': 'Post liked successfully',
            'like': like.to_dict()
        }), 201
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@likes_bp.route('/posts/<int:post_id>/like', methods=['DELETE'])
@jwt_required()
def unlike_post(post_id):
    """Unlike a post."""
    user_id = get_jwt_identity()
    user = User.get_by_id(user_id)
    
    if not user:
        return jsonify({'error': 'User not found'}), 404
    
    post = Post.get_by_id(post_id)
    
    if not post:
        return jsonify({'error': 'Post not found'}), 404
    
    # Check if the user has liked this post
    like = Like.query.filter_by(user_id=user.id, post_id=post.id).first()
    
    if not like:
        return jsonify({'error': 'You have not liked this post'}), 404
    
    try:
        like.delete()
        
        return jsonify({'message': 'Post unliked successfully'}), 200
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@likes_bp.route('/posts/<int:post_id>/likes', methods=['GET'])
@jwt_required()
def get_post_likes(post_id):
    """Get all likes for a post."""
    post = Post.get_by_id(post_id)
    
    if not post:
        return jsonify({'error': 'Post not found'}), 404
    
    # Get pagination parameters
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', 20, type=int)
    
    # Get likes for this post
    likes = Like.query.filter_by(post_id=post_id).order_by(Like.created_at.desc()).paginate(
        page=page,
        per_page=per_page,
        error_out=False
    )
    
    # Serialize likes with user info
    result = likes_schema.dump(
        [like.to_dict(include_user=True) for like in likes.items]
    )
    
    return jsonify({
        'likes': result,
        'pagination': {
            'page': likes.page,
            'pages': likes.pages,
            'per_page': likes.per_page,
            'total': likes.total,
            'has_next': likes.has_next,
            'has_prev': likes.has_prev
        }
    }), 200

@likes_bp.route('/posts/<int:post_id>/liked', methods=['GET'])
@jwt_required()
def check_if_liked(post_id):
    """Check if the current user has liked a specific post."""
    user_id = get_jwt_identity()
    user = User.get_by_id(user_id)
    
    if not user:
        return jsonify({'error': 'User not found'}), 404
    
    post = Post.get_by_id(post_id)
    
    if not post:
        return jsonify({'error': 'Post not found'}), 404
    
    # Check if the user has liked this post
    like = Like.query.filter_by(user_id=user.id, post_id=post.id).first()
    
    return jsonify({
        'liked': like is not None
    }), 200