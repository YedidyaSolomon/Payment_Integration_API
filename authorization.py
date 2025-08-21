from functools import wraps
from model import Merchant
from flask import request, jsonify, g  # 'g' is Flask's global context

def require_api_key(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        auth_header = request.headers.get("Authorization", "")
        if auth_header.startswith("Bearer "):
            api_key = auth_header.split(" ")[1]
        else:
            return jsonify({"message": "Missing or malformed API Key"}), 401

        merchant = Merchant.query.filter_by(api_key=api_key).first()
        if not merchant:
            return jsonify({"message": "Invalid API Key"}), 403

       
        g.merchant = merchant

        return f(*args, **kwargs)
    
    return decorated_function


        
    