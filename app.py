"""
Flask Web Application for NIC Validation
=========================================

This Flask application provides a web interface for validating Sri Lankan
National Identity Card (NIC) numbers using both Regular Expressions and DFA.

Features:
- Simple and clean web interface
- Real-time NIC validation
- Information extraction from NEW NIC (birth year, gender)
- DFA simulation visualization
- Support for both OLD and NEW NIC formats

Routes:
- /: Home page with validation form
- /validate: API endpoint for NIC validation (POST)

How to run:
1. Install Flask: pip install flask
2. Run: python app.py
3. Open browser: http://localhost:5000
"""

from flask import Flask, render_template, request, jsonify
from nic_validator import NICValidator
from dfa_validator import validate_nic_with_dfa

# Initialize Flask application
app = Flask(__name__)

# Initialize NIC validator
validator = NICValidator()


@app.route('/')
def index():
    """
    Render the home page with NIC validation form.
    
    Returns:
        HTML template for the main interface
    """
    return render_template('index.html')


@app.route('/validate', methods=['POST'])
def validate():
    """
    Validate NIC number and return results.
    
    This endpoint accepts a NIC number via POST request,
    validates it using both RE and DFA methods, and returns
    comprehensive validation results including extracted information.
    
    Request JSON:
        {
            "nic": "199923456789"
        }
    
    Response JSON:
        {
            "nic": "199923456789",
            "valid": true,
            "validation_result": "VALID NEW NIC",
            "nic_type": "NEW",
            "info": {
                "birth_year": 1999,
                "gender": "Male",
                "day_code": 234,
                "actual_day": 234
            },
            "dfa_result": {
                "valid": true,
                "type": "VALID NEW NIC",
                "dfa_used": "NEW_NIC_DFA",
                "transitions": [...]
            }
        }
    
    Returns:
        JSON response with validation results
    """
    try:
        # Get NIC from request
        data = request.get_json()
        nic = data.get('nic', '').strip()
        
        # Validate input
        if not nic:
            return jsonify({
                'error': 'NIC number is required',
                'valid': False
            }), 400
        
        # Perform validation using Regular Expression
        re_result = validator.get_detailed_validation(nic)
        
        # Perform validation using DFA
        dfa_result = validate_nic_with_dfa(nic)
        
        # Combine results
        response = {
            'nic': nic,
            'valid': re_result['is_valid'],
            'validation_result': re_result['validation_result'],
            'nic_type': re_result['nic_type'],
            'info': re_result['info'],
            'dfa_result': {
                'valid': dfa_result['valid'],
                'type': dfa_result['type'],
                'dfa_used': dfa_result['dfa_used'],
                'transitions': dfa_result['transitions']
            }
        }
        
        return jsonify(response), 200
        
    except Exception as e:
        return jsonify({
            'error': f'Internal server error: {str(e)}',
            'valid': False
        }), 500


@app.route('/api/info')
def api_info():
    """
    Provide API information and usage instructions.
    
    Returns:
        JSON with API documentation
    """
    return jsonify({
        'name': 'NIC Validator API',
        'version': '1.0',
        'description': 'Validate Sri Lankan NIC numbers using RE and DFA',
        'endpoints': {
            '/': 'Web interface',
            '/validate': 'POST endpoint for NIC validation',
            '/api/info': 'API information'
        },
        'supported_formats': {
            'OLD_NIC': '9 digits followed by V or X (e.g., 931234567V)',
            'NEW_NIC': '12 digits (e.g., 199923456789)'
        },
        'usage_example': {
            'method': 'POST',
            'endpoint': '/validate',
            'content_type': 'application/json',
            'body': {
                'nic': '199923456789'
            }
        }
    }), 200


# Error handlers
@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors"""
    return jsonify({
        'error': 'Not found',
        'message': 'The requested resource was not found'
    }), 404


@app.errorhandler(500)
def internal_error(error):
    """Handle 500 errors"""
    return jsonify({
        'error': 'Internal server error',
        'message': 'An unexpected error occurred'
    }), 500


# Main entry point
if __name__ == '__main__':
    print("=" * 80)
    print("NIC Validator - Flask Web Application")
    print("=" * 80)
    print("\nStarting server...")
    print("Access the application at: http://localhost:5000")
    print("API documentation at: http://localhost:5000/api/info")
    print("\nPress Ctrl+C to stop the server")
    print("=" * 80)
    
    # Run the Flask application
    # debug=True enables auto-reload and detailed error messages
    # Use debug=False in production
    app.run(debug=True, host='0.0.0.0', port=5000)
