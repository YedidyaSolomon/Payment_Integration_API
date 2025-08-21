from flask import Blueprint, request, jsonify
from app import db  # Import db from app.py now
from model import Merchant, PaymentRequest  # Import Merchant model
from model import PaymentRequest
from flask_jwt_extended import create_access_token
from werkzeug.security import generate_password_hash
from authorization import require_api_key  
import secrets
from flask import current_app 
from flask import request, jsonify, g
import uuid


auth_bp = Blueprint("auth", __name__)

@auth_bp.route("/protected", methods=["GET"])
@require_api_key  
def protected_route():
    return jsonify({"message": "This route is protected by an API key!"})

@auth_bp.route("/register", methods=["POST"])
def register():
    data = request.get_json()
    email = data.get("email")
    password = data.get("password")
    confirm_password = data.get("confirm_password")
    company_name = data.get("company_name")  
    
    if(confirm_password != password):
        return jsonify({"message": "you entered incorrect password!!"}), 400

    existing_merchant = Merchant.query.filter_by(email=email).first()
    if existing_merchant:
        return jsonify({"message": "Merchant with this email already exists"}), 400
    
    
    new_merchant = Merchant(company_name=company_name, email=email)
    new_merchant.set_password(password)
    new_merchant.generate_merchant_api_key()

    db.session.add(new_merchant)
    db.session.commit()

    return jsonify({
        "message": "Merchant created successfully",
        "api_key": new_merchant.api_key
    }), 201

@auth_bp.route("/login", methods=["POST"])
def login():
    data = request.get_json()
    email = data.get("email")
    password = data.get("password")

    merchant = Merchant.query.filter_by(email=email).first()
    if not merchant or not merchant.check_password(password):
        return jsonify({"message": "Invalid email or password"}), 400
    
    
    ###it need anothe parameter i will check later
    access_token = create_access_token(identity=merchant.id)

    return jsonify({
        "message": "Login successful",
        "access_token": access_token
    }), 200


#@auth_bp.route("/createPayment", methods=["POST"])

@auth_bp.route("/create-payment", methods=["POST"])
@require_api_key
def create_payment():
    chapa_key = current_app.config["CHAPA_SECRET_KEY"]
    data = request.get_json()
    merchant = g.merchant                                                                
    print("Authenticated merchant email:", merchant.email)  
    amount = data.get("amount")
    currency = data.get("currency")
    email = data.get("email")
    first_name =  data.get("first_name")
    last_name = data.get("last_name")
    phone_number = data.get("phone_number")

    if not all([amount, email, first_name, last_name, phone_number]):
        return jsonify({"error" : "missing required fields"}), 400
    
    tx_ref = f"{merchant.company_name}-{uuid.uuid4().hex[:8]}"
    
    payment = PaymentRequest(
        amount=amount,
        currency=currency,
        status="Pending",
        merchant_id = merchant.id,
        chapa_tx_ref = tx_ref
    )

    ##send to chapa
    chapa_url = "https://api.chapa.co/v1/transaction/initialize"
    headers={
        "Authorization": f"Bearer {chapa_key}",
        "Content_Type": "application/json"
 
    }
    payload = {
        "amount": str(amount),
        "currency": currency,
        "email": email,
        "first_name": first_name,
        "last_name": last_name,
        "phone_number": phone_number,
        "tx_ref": tx_ref,
        #"callback_url": "https://google.com/webhook",
        #"return_url": "https://yourdomain.com/thank-you",
        "customization": {
            "title": "Merchant Payment",
            "description": f"Payment for {merchant.company_name}"
        }
    }

    
    
    try:
        response = request.post(chapa_url, json=payload, headers=headers)
        chapa_data = response.json()

        if response.status_code == 200 and chapa_data.get("status")=="success":
            payment.chapa_checkout_url = chapa_data["data"]["checkout_url"]
            
            
            return jsonify({ 
                "message": "Payment creation access granted",
                "checkout_url": chapa_data["data"]["checkout_url"],
                "tx_ref": tx_ref
                })
               
            
        else:
            return jsonify({"error": chapa_data.get("message", "chapa error")})
    except Exception as e:
        return jsonify({"error": str(e)}), 500
    
    
    

