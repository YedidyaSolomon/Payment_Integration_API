# Payment Integration API

A Flask-based payment integration API designed for Ethiopian merchants, featuring secure payment processing through Chapa payment gateway.

## 🚀 Current Status

**🚧 IN DEVELOPMENT - Core Structure Complete, Features in Progress**

This API is currently under development with core structure implemented but key features still pending.

## 📋 Features

### ✅ Completed Features
- **Basic Structure**: Flask app factory, database models, configuration
- **Authentication**: Merchant registration and login system
- **Database**: SQLite with SQLAlchemy ORM
- **Security**: Password hashing and API key generation

### 🔄 In Progress Features
- **Payment Processing**: Basic payment creation implemented
- **Chapa Integration**: Initial integration setup

### ❌ Pending Features
- **Transaction Verification**: Missing webhook handling and verification
- **Payment Status Tracking**: No real-time status updates
- **Transaction History**: No endpoint for retrieving past transactions
- **Refund Processing**: No refund functionality
- **Payment Validation**: Missing comprehensive validation
- **Error Handling**: Basic error handling needs improvement
- **API Documentation**: No OpenAPI/Swagger documentation
- **Testing**: No comprehensive tests implemented

### 🔧 Technical Stack
- **Backend**: Flask (Python 3.x)
- **Database**: SQLite with SQLAlchemy ORM
- **Authentication**: JWT tokens + API key authentication
- **Payment Gateway**: Chapa (Ethiopian payment processor)
- **Security**: bcrypt password hashing

## 🏗️ Architecture

```
Payment_integrationAPI/
├── app.py                 # Flask application factory
├── config.py             # Configuration management
├── model.py              # Database models (Merchant, PaymentRequest)
├── routes.py             # API endpoints (incomplete)
├── authorization.py      # Authentication middleware
├── requirements.txt      # Dependencies
├── Keys.env             # Environment variables (not in repo)
└── instance/
    └── merchant.db       # SQLite database
```

## 🔌 API Endpoints

### Authentication
| Method | Endpoint | Description | Status |
|--------|----------|-------------|--------|
| POST | `/api/auth/register` | Register new merchant | ✅ Complete |
| POST | `/api/auth/login` | Merchant login with JWT | ✅ Complete |
| GET | `/api/auth/protected` | Protected route example | ✅ Complete |

### Payment Processing
| Method | Endpoint | Description | Status |
|--------|----------|-------------|--------|
| POST | `/api/auth/create-payment` | Create new payment request | ⚠️ Basic implementation |
| GET | `/api/auth/transactions` | Get transaction history | ❌ Missing |
| GET | `/api/auth/verify-payment/<tx_ref>` | Verify payment status | ❌ Missing |
| POST | `/api/auth/refund` | Process refund | ❌ Missing |

### Webhooks
| Method | Endpoint | Description | Status |
|--------|----------|-------------|--------|
| POST | `/api/auth/webhook` | Handle Chapa webhooks | ❌ Missing |

## 🚀 Quick Start

### Prerequisites
- Python 3.7+
- pip package manager

### Installation
1. Clone the repository
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Set up environment variables in `Keys.env`:
   ```
   flask_secret_key=your_secret_key
   jwt_secret_key=your_jwt_secret
   DATABASE_URI=sqlite:///instance/merchant.db
   CHAPA_SECRET_KEY=your_chapa_secret_key
   CHAPApp_Key=your_chapa_app_key
   ```
4. Initialize database:
   ```bash
   python app.py
   ```

### Current Limitations
- Transaction verification is not implemented
- No webhook handling for payment status updates
- Missing comprehensive error handling
- No transaction history endpoint
- Basic payment creation only

## 🔐 Authentication

### API Key Authentication
Include your API key in the Authorization header:
```
Authorization: Bearer your-api-key-here
```

### JWT Token Authentication
After login, use the JWT token:
```
Authorization: Bearer your-jwt-token-here
```

## 📊 Database Schema

### Merchants Table
- `id`: UUID primary key
- `company_name`: Merchant company name
- `email`: Unique email address
- `password_hash`: Encrypted password
- `api_key`: Unique API key for authentication
- `created_at`: Registration timestamp

### Payment Requests Table
- `id`: Auto-increment primary key
- `merchant_id`: Foreign key to merchants
- `amount`: Payment amount
- `currency`: Currency code (ETB)
- `chapa_tx_ref`: Chapa transaction reference
- `status`: Payment status (pending/success/failed)
- `created_at`: Transaction timestamp

## 🚧 Development Roadmap

### Phase 1: Core Features (Current)
- [x] Basic structure and authentication
- [x] Database models
- [x] Payment creation endpoint

### Phase 2: Payment Processing (Next)
- [ ] Transaction verification endpoint
- [ ] Webhook handling for payment status
- [ ] Transaction history endpoint
- [ ] Payment status tracking

### Phase 3: Advanced Features
- [ ] Refund processing
- [ ] Payment validation
- [ ] Comprehensive error handling
- [ ] API documentation (OpenAPI/Swagger)
- [ ] Unit tests

### Phase 4: Production Ready
- [ ] Logging and monitoring
- [ ] Rate limiting
- [ ] Database migrations
- [ ] Production deployment guide

## 🧪 Testing Checklist

- [ ] Merchant registration endpoint
- [ ] Merchant login endpoint
- [ ] Payment creation endpoint
- [ ] API key authentication
- [ ] JWT token validation
- [ ] Database operations
- [ ] Chapa integration
- [ ] Error handling
- [ ] Transaction verification
- [ ] Webhook handling
- [ ] Transaction history

## 📝 Next Steps

1. **Implement transaction verification**
2. **Add webhook handling for payment status**
3. **Create transaction history endpoint**
4. **Add comprehensive error handling**
5. **Implement payment validation**
6. **Add unit tests**
7. **Create API documentation**

## 🤝 Contributing

This project is actively under development. Contributions are welcome! Please check the development roadmap for current priorities.

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

## 📞 Support

For questions or support, please open an issue in the GitHub repository.
