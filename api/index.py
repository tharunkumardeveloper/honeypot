from flask import Flask, request, jsonify
from flask_cors import CORS
import os
import time
from datetime import datetime

app = Flask(__name__)
CORS(app)

# Your honeypot API key - change this to your own secret key
VALID_API_KEY = os.environ.get('HONEYPOT_API_KEY', 'honeypot-secret-key-12345')

# Store interaction logs (in production, use a database)
interaction_logs = []

def log_interaction(data):
    """Log all interactions with the honeypot"""
    log_entry = {
        "timestamp": datetime.utcnow().isoformat(),
        "ip": request.remote_addr,
        "headers": dict(request.headers),
        "data": data,
        "authenticated": request.headers.get('x-api-key') == VALID_API_KEY
    }
    interaction_logs.append(log_entry)
    # Keep only last 100 logs
    if len(interaction_logs) > 100:
        interaction_logs.pop(0)
    return log_entry

@app.route('/', methods=['GET'])
def home():
    return jsonify({
        "service": "Honeypot API",
        "status": "active",
        "message": "This is a honeypot service for security testing",
        "endpoints": {
            "/interact": "POST - Main interaction endpoint (requires x-api-key)",
            "/status": "GET - Check honeypot status"
        }
    })

@app.route('/status', methods=['GET'])
def status():
    """Public status endpoint"""
    return jsonify({
        "status": "active",
        "uptime": "running",
        "total_interactions": len(interaction_logs),
        "message": "Honeypot is operational"
    })

@app.route('/interact', methods=['POST', 'OPTIONS'])
def interact():
    """Main honeypot interaction endpoint"""
    if request.method == 'OPTIONS':
        return '', 204
    
    # Get API key from header
    api_key = request.headers.get('x-api-key')
    
    # Check authentication
    if not api_key:
        log_interaction({"error": "missing_api_key", "data": request.get_json()})
        return jsonify({
            "success": False,
            "error": "Missing x-api-key header",
            "message": "Authentication required"
        }), 401
    
    if api_key != VALID_API_KEY:
        log_interaction({"error": "invalid_api_key", "provided_key": api_key, "data": request.get_json()})
        return jsonify({
            "success": False,
            "error": "Invalid API key",
            "message": "Authentication failed"
        }), 403
    
    # Valid authentication - process the request
    try:
        data = request.get_json()
        
        if not data:
            return jsonify({
                "success": False,
                "error": "No JSON data provided"
            }), 400
        
        # Log the interaction
        log_entry = log_interaction(data)
        
        # Simulate honeypot behavior - respond as if processing
        response = {
            "success": True,
            "message": "Interaction recorded",
            "honeypot_response": {
                "received_at": log_entry["timestamp"],
                "data_processed": True,
                "interaction_id": len(interaction_logs),
                "echo": data  # Echo back what was sent
            }
        }
        
        return jsonify(response), 200
        
    except Exception as e:
        log_interaction({"error": str(e)})
        return jsonify({
            "success": False,
            "error": f"Server error: {str(e)}"
        }), 500

@app.route('/logs', methods=['GET'])
def get_logs():
    """Get interaction logs (protected endpoint)"""
    api_key = request.headers.get('x-api-key')
    
    if api_key != VALID_API_KEY:
        return jsonify({
            "success": False,
            "error": "Unauthorized"
        }), 401
    
    return jsonify({
        "success": True,
        "total_logs": len(interaction_logs),
        "logs": interaction_logs[-10:]  # Return last 10 logs
    })

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=True)
