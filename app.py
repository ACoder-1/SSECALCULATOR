from flask import Flask, request, jsonify
from flask_cors import CORS
import logging

app = Flask(__name__)
CORS(app)

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def validate_input(data):
    """Validate input data"""
    if not data:
        return False, "No data provided"
    
    if 'num1' not in data or 'num2' not in data:
        return False, "Missing required parameters: num1 and num2"
    
    try:
        float(data['num1'])
        float(data['num2'])
    except (ValueError, TypeError):
        return False, "Both num1 and num2 must be numbers"
    
    return True, None

@app.route('/api/health', methods=['GET'])
def health():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'service': 'Calculator API',
        'version': '1.0.0'
    }), 200

@app.route('/api/calculate/add', methods=['POST'])
def add():
    """Addition endpoint"""
    data = request.get_json()
    
    is_valid, error = validate_input(data)
    if not is_valid:
        return jsonify({
            'success': False,
            'error': error,
            'error_code': 'INVALID_INPUT'
        }), 400
    
    try:
        num1 = float(data['num1'])
        num2 = float(data['num2'])
        result = num1 + num2
        
        logger.info(f"Addition: {num1} + {num2} = {result}")
        
        return jsonify({
            'success': True,
            'operation': 'addition',
            'num1': num1,
            'num2': num2,
            'result': result
        }), 200
    except Exception as e:
        logger.error(f"Addition error: {str(e)}")
        return jsonify({
            'success': False,
            'error': str(e),
            'error_code': 'CALCULATION_ERROR'
        }), 500

@app.route('/api/calculate/subtract', methods=['POST'])
def subtract():
    """Subtraction endpoint"""
    data = request.get_json()
    
    is_valid, error = validate_input(data)
    if not is_valid:
        return jsonify({
            'success': False,
            'error': error,
            'error_code': 'INVALID_INPUT'
        }), 400
    
    try:
        num1 = float(data['num1'])
        num2 = float(data['num2'])
        result = num1 - num2
        
        logger.info(f"Subtraction: {num1} - {num2} = {result}")
        
        return jsonify({
            'success': True,
            'operation': 'subtraction',
            'num1': num1,
            'num2': num2,
            'result': result
        }), 200
    except Exception as e:
        logger.error(f"Subtraction error: {str(e)}")
        return jsonify({
            'success': False,
            'error': str(e),
            'error_code': 'CALCULATION_ERROR'
        }), 500

@app.route('/api/calculate/multiply', methods=['POST'])
def multiply():
    """Multiplication endpoint"""
    data = request.get_json()
    
    is_valid, error = validate_input(data)
    if not is_valid:
        return jsonify({
            'success': False,
            'error': error,
            'error_code': 'INVALID_INPUT'
        }), 400
    
    try:
        num1 = float(data['num1'])
        num2 = float(data['num2'])
        result = num1 * num2
        
        logger.info(f"Multiplication: {num1} * {num2} = {result}")
        
        return jsonify({
            'success': True,
            'operation': 'multiplication',
            'num1': num1,
            'num2': num2,
            'result': result
        }), 200
    except Exception as e:
        logger.error(f"Multiplication error: {str(e)}")
        return jsonify({
            'success': False,
            'error': str(e),
            'error_code': 'CALCULATION_ERROR'
        }), 500

@app.route('/api/calculate/divide', methods=['POST'])
def divide():
    """Division endpoint"""
    data = request.get_json()
    
    is_valid, error = validate_input(data)
    if not is_valid:
        return jsonify({
            'success': False,
            'error': error,
            'error_code': 'INVALID_INPUT'
        }), 400
    
    try:
        num1 = float(data['num1'])
        num2 = float(data['num2'])
        
        if num2 == 0:
            logger.warning(f"Division by zero attempt: {num1} / 0")
            return jsonify({
                'success': False,
                'error': 'Division by zero is not allowed',
                'error_code': 'DIV_BY_ZERO'
            }), 400
        
        result = num1 / num2
        
        logger.info(f"Division: {num1} / {num2} = {result}")
        
        return jsonify({
            'success': True,
            'operation': 'division',
            'num1': num1,
            'num2': num2,
            'result': result
        }), 200
    except Exception as e:
        logger.error(f"Division error: {str(e)}")
        return jsonify({
            'success': False,
            'error': str(e),
            'error_code': 'CALCULATION_ERROR'
        }), 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)