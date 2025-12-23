from flask import jsonify

def success_response(message=None, data=None, status_code=200):
    """Create a success response."""
    response = {}
    
    if message:
        response['message'] = message
    
    if data is not None:
        response['data'] = data
    
    return jsonify(response), status_code

def error_response(message, status_code=400, errors=None):
    """Create an error response."""
    response = {'error': message}
    
    if errors:
        response['errors'] = errors
    
    return jsonify(response), status_code

def paginated_response(data, pagination, message=None, status_code=200):
    """Create a paginated response."""
    response = {}
    
    if message:
        response['message'] = message
    
    response['data'] = data
    response['pagination'] = pagination
    
    return jsonify(response), status_code