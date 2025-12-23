from flask import jsonify
from werkzeug.exceptions import HTTPException
from marshmallow import ValidationError
from sqlalchemy.exc import IntegrityError
from app.utils.response_formatter import error_response

def register_error_handlers(app):
    """Register error handlers for the Flask app."""
    
    @app.errorhandler(400)
    def bad_request(error):
        """Handle 400 Bad Request errors."""
        if isinstance(error, ValidationError):
            return error_response(
                message="Validation error",
                status_code=400,
                errors=error.messages
            )
        return error_response(str(error), 400)
    
    @app.errorhandler(401)
    def unauthorized(error):
        """Handle 401 Unauthorized errors."""
        return error_response("Unauthorized", 401)
    
    @app.errorhandler(403)
    def forbidden(error):
        """Handle 403 Forbidden errors."""
        return error_response("Forbidden", 403)
    
    @app.errorhandler(404)
    def not_found(error):
        """Handle 404 Not Found errors."""
        return error_response("Resource not found", 404)
    
    @app.errorhandler(409)
    def conflict(error):
        """Handle 409 Conflict errors."""
        return error_response(str(error), 409)
    
    @app.errorhandler(413)
    def request_entity_too_large(error):
        """Handle 413 Request Entity Too Large errors."""
        return error_response("File too large", 413)
    
    @app.errorhandler(500)
    def internal_server_error(error):
        """Handle 500 Internal Server Error errors."""
        return error_response("Internal server error", 500)
    
    @app.errorhandler(IntegrityError)
    def handle_integrity_error(error):
        """Handle database integrity errors."""
        if "unique constraint" in str(error).lower():
            return error_response("Resource already exists", 409)
        elif "foreign key constraint" in str(error).lower():
            return error_response("Referenced resource does not exist", 400)
        return error_response("Database error", 500)
    
    @app.errorhandler(ValidationError)
    def handle_validation_error(error):
        """Handle Marshmallow validation errors."""
        return error_response(
            message="Validation error",
            status_code=400,
            errors=error.messages
        )
    
    @app.errorhandler(HTTPException)
    def handle_http_exception(error):
        """Handle HTTP exceptions."""
        return error_response(error.description, error.code)
    
    @app.errorhandler(Exception)
    def handle_generic_exception(error):
        """Handle all other exceptions."""
        return error_response("An unexpected error occurred", 500)