from flask import Flask, request, jsonify
from flask_cors import CORS
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address
import logging
import re
import math

app = Flask(__name__)
CORS(app)

# Add rate limiting
limiter = Limiter(
    app=app,
    key_func=get_remote_address,
    default_limits=["100 per hour", "20 per minute"]
)

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Security: Input validation with type checking and range limits
def validate_and_sanitize_input(data):
    """Enhanced input validation with security checks"""
    
    # Check if data exists
    if not data or not isinstance(data, dict):
        return False, "Invalid request format", None, None
    
    # Check required fields
    if 'num1' not in data or 'num2' not in data:
        return False, "Missing required parameters: num1 and num2", None, None
    
    try:
        # Convert to float
        num1 = float(data['num1'])
        num2 = float(data['num2'])
        
        # Security: Check for reasonable number ranges
        MAX_VALUE = 1e10
        MIN_VALUE = -1e10
        
        if not (MIN_VALUE <= num1 <= MAX_VALUE):
            return False, f"num1 must be between {MIN_VALUE} and {MAX_VALUE}", None, None
        
        if not (MIN_VALUE <= num2 <= MAX_VALUE):
            return False, f"num2 must be between {MIN_VALUE} and {MAX_VALUE}", None, None
        
        # Security: Check for special float values
        if not (math.isfinite(num1) and math.isfinite(num2)):
            return False, "Numbers must be finite values", None, None
        
        return True, None, num1, num2
        
    except (ValueError, TypeError) as e:
        logger.warning(f"Invalid input type: {e}")
        return False, "Both num1 and num2 must be valid numbers", None, None
    except Exception as e:
        logger.error(f"Validation error: {e}")
        return False, "Input validation failed", None, None

# Add Content-Type validation middleware
@app.before_request
def validate_content_type():
    """Security: Validate Content-Type for POST requests"""
    if request.method == 'POST':
        if not request.is_json:
            return jsonify({
                'success': False,
                'error': 'Content-Type must be application/json',
                'error_code': 'INVALID_CONTENT_TYPE'
            }), 415  # Unsupported Media Type

@app.route('/api/calculate/add', methods=['POST'])
@limiter.limit("10 per minute")
def add():
    """Addition endpoint with enhanced security"""
    data = request.get_json()
    
    is_valid, error, num1, num2 = validate_and_sanitize_input(data)
    if not is_valid:
        return jsonify({
            'success': False,
            'error': error,
            'error_code': 'INVALID_INPUT'
        }), 400
    
    try:
        result = num1 + num2
        logger.info(f"Addition: {num1} + {num2} = {result}")
        
        return jsonify({
            'success': True,
            'operation': 'addition',
            'num1': num1,
            'num2': num2,
            'result': round(result, 10)  # Limit precision
        }), 200
    except Exception as e:
        logger.error(f"Addition error: {str(e)}")
        return jsonify({
            'success': False,
            'error': 'Calculation error occurred',
            'error_code': 'CALCULATION_ERROR'
        }), 500