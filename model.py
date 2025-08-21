from datetime import datetime
import secrets
from werkzeug.security import generate_password_hash, check_password_hash
import uuid
from app import db 


class Merchant(db.Model): 
    __tablename__ = 'merchants'

    id = db.Column(db.Integer(), primary_key=True, default=lambda: str(uuid.uuid4()))
    company_name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(255), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    api_key = db.Column(db.String(100), unique=True, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    
    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    
    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

    
    def generate_merchant_api_key(self):
        self.api_key = secrets.token_hex(32)  
    
class PaymentRequest(db.Model):
    __tablename__ = 'Payment_Request'

    id = db.Column(db.Integer, primary_key=True)
    merchant_id = db.Column(db.Integer, db.ForeignKey('merchants.id'), nullable=False)
    api_key_used = db.Column(db.String(64), nullable=False)
    chapa_tx_ref = db.Column(db.String(100), unique=True, nullable=False)
    amount = db.Column(db.Float, nullable=False)
    currency = db.Column(db.String(3), nullable=False)
    customer_email = db.Column(db.String(255))
    callback_url = db.Column(db.String(200), unique=True)
    redirect_url = db.Column(db.String(512))
    status = db.Column(db.String(20), default='pending')
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
