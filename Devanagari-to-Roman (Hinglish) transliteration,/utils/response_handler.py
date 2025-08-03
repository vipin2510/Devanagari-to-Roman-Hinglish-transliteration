from flask import jsonify
from datetime import datetime

class ResponseHandler:
    """
    Standardized response handler for API endpoints
    """
    
    @staticmethod
    def success(data, message="Success", status_code=200):
        """
        Generate success response
        """
        response = {
            'status': 'success',
            'message': message,
            'data': data,
            'timestamp': datetime.utcnow().isoformat()
        }
        return jsonify(response), status_code
    
    @staticmethod
    def error(message, status_code=400, details=None):
        """
        Generate error response
        """
        response = {
            'status': 'error',
            'message': message,
            'timestamp': datetime.utcnow().isoformat()
        }
        
        if details:
            response['details'] = details
            
        return jsonify(response), status_code
    
    @staticmethod
    def validation_error(errors, message="Validation failed"):
        """
        Generate validation error response
        """
        return ResponseHandler.error(message, 422, {'validation_errors': errors})
