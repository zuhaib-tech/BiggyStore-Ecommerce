# RedStore - Shopping Cart System with Card Payment

## 🎯 Project Overview

A complete e-commerce shopping cart system with:
- ✅ User Registration & Login (Backend Connected)
- ✅ Product Management
- ✅ Shopping Cart (Database Backed)
- ✅ Multi-Card Type Payment Support (Visa, Mastercard, American Express, Discover)
- ✅ Advanced Card Validation (Luhn Algorithm)
- ✅ RESTful API with SQLite Database

---

## 📋 Features

### 1. User Management
- User registration with email validation
- User login with password verification
- Session management using localStorage
- User data stored in SQLite database

### 2. Product Management
- 4 sample products available
- Products linked to users in database
- Add to cart functionality
- Real-time inventory tracking

### 3. Shopping Cart
- Add items to cart
- Remove individual items
- Clear entire cart
- View cart totals with tax calculation
- Cart data persisted in database

### 4. Payment Processing
- Support for 4 major card types:
  - **Visa** (16 digits, starts with 4)
  - **Mastercard** (16 digits, starts with 51-55)
  - **American Express** (15 digits, starts with 34/37)
  - **Discover** (16 digits, starts with 6011/65)

### 5. Card Validation
- ✅ Luhn algorithm validation
- ✅ Card type format verification
- ✅ Expiry date validation (not expired)
- ✅ CVV length validation (3 for standard, 4 for Amex)
- ✅ Comprehensive error messages

### 6. Database
SQLite with 4 main tables:
- **Users** - User accounts
- **Items** - Products
- **Carts** - Shopping carts
- **CartItems** - Items in cart

---

## 🚀 Getting Started

### Prerequisites
- Python 3.7+
- Flask
- SQLAlchemy
- Flask-CORS

### Installation

1. **Navigate to project directory**
```bash
cd e:\acp project
```

2. **Install dependencies**
```bash
pip install flask flask-sqlalchemy flask-cors
```

3. **Run the application**
```bash
python app.py
```

4. **Access the application**
```
Home: http://localhost:5000/
Account: http://localhost:5000/account
Products: http://localhost:5000/products
Cart: http://localhost:5000/cart
Demo/Guide: http://localhost:5000/demo
```

---

## 📁 Project Structure

```
e:\acp project\
├── app.py                 # Flask app initialization
├── models.py              # Database models (User, Item, Cart, CartItem)
├── routes.py              # API routes with card validation
├── requirements.txt       # Python dependencies
├── setup_db.py            # Database setup script
├── test_add_to_cart.py    # Comprehensive test script
├── test_cart_simple.py    # Simple test script
├── SYSTEM_GUIDE.md        # Complete system documentation
├── README.md              # This file
│
├── templates/             # HTML templates
│   ├── index.html         # Home page
│   ├── account.html       # Login/Register (Backend Connected)
│   ├── products.html      # Product listing (Backend Connected)
│   ├── cart.html          # Shopping cart (Backend Connected)
│   ├── productdetails.html# Product details
│   └── demo.html          # Test guide & features
│
├── static/                # Static files
│   ├── style.css          # Main stylesheet
│   └── images/            # Product images
│
└── instance/              # SQLite database
    └── acp_database.db    # Database file
```

---

## 💳 Test Card Numbers

### Visa
```
Number: 4532 0151 1283 0366
Expiry: 12/2025
CVV: 123
```

### Mastercard
```
Number: 5425 2330 1010 3442
Expiry: 06/2026
CVV: 456
```

### American Express
```
Number: 3742 4545 54 00126
Expiry: 08/2025
CVV: 1234
```

### Discover
```
Number: 6011 6011 6011 6611
Expiry: 03/2027
CVV: 789
```

---

## 🔌 API Endpoints

### Authentication
```
POST /api/users
  Register new user
  Body: { username, email, password }

GET /api/users
  Get all users (for login validation)
```

### Products
```
POST /api/items
  Create new item
  Body: { name, description, user_id }

GET /api/items
  Get all items

GET /api/items/{id}
  Get specific item

PUT /api/items/{id}
  Update item

DELETE /api/items/{id}
  Delete item
```

### Shopping Cart (MAIN FEATURE)
```
POST /api/add-to-cart
  Add item to cart with FULL card validation
  Body: {
    user_id: number,
    item_id: number,
    quantity: number,
    card_type: "visa|mastercard|amex|discover",
    card_details: {
      card_number: string,
      expiry_month: number (1-12),
      expiry_year: number,
      cvv: string
    }
  }
  
GET /api/cart/{user_id}
  View user's cart items

DELETE /api/cart/{user_id}/items/{item_id}
  Remove item from cart

DELETE /api/cart/{user_id}/clear
  Clear entire cart
```

---

## 🔐 Card Validation Flow

```
1. User enters card details in checkout form
2. Frontend validates format locally
3. Submit to POST /api/add-to-cart
4. Backend validates:
   ├── Card type matches selected option
   ├── Card number format (pattern matching)
   ├── Luhn algorithm check (mathematical validity)
   ├── Expiry date (not in past)
   └── CVV length (3 or 4 digits)
5. If all validations pass:
   ├── Item added to cart in database
   ├── CartItem record created
   └── Success response returned
6. If any validation fails:
   └── Error message returned with details
```

---

## 📊 Database Schema

### Users Table
```sql
CREATE TABLE users (
  id INTEGER PRIMARY KEY,
  username VARCHAR(80) UNIQUE NOT NULL,
  email VARCHAR(120) UNIQUE NOT NULL,
  password VARCHAR(255) NOT NULL,
  created_at DATETIME DEFAULT CURRENT_TIMESTAMP
)
```

### Items Table
```sql
CREATE TABLE items (
  id INTEGER PRIMARY KEY,
  name VARCHAR(120) NOT NULL,
  description TEXT,
  user_id INTEGER NOT NULL,
  created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
  FOREIGN KEY(user_id) REFERENCES users(id)
)
```

### Carts Table
```sql
CREATE TABLE carts (
  id INTEGER PRIMARY KEY,
  user_id INTEGER NOT NULL,
  created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
  updated_at DATETIME DEFAULT CURRENT_TIMESTAMP,
  FOREIGN KEY(user_id) REFERENCES users(id)
)
```

### CartItems Table
```sql
CREATE TABLE cart_items (
  id INTEGER PRIMARY KEY,
  cart_id INTEGER NOT NULL,
  item_id INTEGER NOT NULL,
  quantity INTEGER DEFAULT 1,
  created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
  FOREIGN KEY(cart_id) REFERENCES carts(id),
  FOREIGN KEY(item_id) REFERENCES items(id)
)
```

---

## 🧪 Testing

### Run Full Test Suite
```bash
python test_add_to_cart.py
```

### Run Simple Test
```bash
python test_cart_simple.py
```

### Manual Testing Steps

1. **Create Account**
   - Go to http://localhost:5000/account
   - Click "Register"
   - Fill in username, email, password
   - Submit → User created in database

2. **Login**
   - Click "Login" tab
   - Enter your credentials
   - Submit → Session stored in localStorage

3. **Add Items to Cart**
   - Go to http://localhost:5000/products
   - Click "Add to Cart" on products
   - Items added to database

4. **View Cart**
   - Click cart icon
   - See items with quantities and totals

5. **Checkout**
   - Click "Proceed to Checkout"
   - Payment form appears
   - Enter card details using test cards above
   - Submit payment → Full validation occurs

6. **Test Validation**
   - Try invalid card: 0000000000000000
   - Try expired card: year 2020
   - Try wrong CVV length
   - See appropriate error messages

---

## ✨ Key Implementation Details

### Card Validation
- Uses regex patterns for format validation
- Implements Luhn algorithm for mathematical validation
- Supports all 4 major card types
- Clear error messages for each validation failure

### Database Integration
- SQLAlchemy ORM for database operations
- Automatic database initialization on app startup
- Foreign key relationships between User, Item, Cart, and CartItem

### Frontend-Backend Connection
- Fetch API for all HTTP requests
- JSON data format for all communication
- LocalStorage for session management
- Real-time error and success messages

### Security Features
- Password hashing (SHA-256)
- Card number validated but never stored
- User session validation on cart operations
- CORS enabled for cross-origin requests

---

## 🐛 Troubleshooting

### Server Won't Start
```bash
# Check if port 5000 is in use
# Kill existing process or change port in app.py
```

### Database Errors
```bash
# Delete instance/acp_database.db to reset
# Restart app.py to recreate database
```

### Card Validation Fails
```
Check test card numbers above match exactly
Ensure expiry year is 2025 or later
For AmEx, CVV must be 4 digits (not 3)
```

### Items Not in Cart
```
Verify user ID is correct
Check that items exist in database
Try adding items again
```

---

## 🎓 Learning Outcomes

This project demonstrates:
- ✅ Flask web framework
- ✅ SQLAlchemy ORM
- ✅ RESTful API design
- ✅ Card payment processing
- ✅ Client-side validation
- ✅ Server-side validation
- ✅ Session management
- ✅ Error handling
- ✅ Database relationships
- ✅ Frontend-backend integration

---

## 📞 Support

For detailed information:
1. Check `/demo` page for visual testing guide
2. Read SYSTEM_GUIDE.md for complete documentation
3. Review test scripts for examples
4. Check browser console for errors (F12)

---

**System Status: ✅ FULLY FUNCTIONAL**

All components integrated with working database and card validation!

- `user_id` - Integer (Foreign Key to User)
- `created_at` - DateTime

## API Endpoints

### User Endpoints

**GET /api/users**
- Get all users
- Response: Array of user objects

**GET /api/users/<user_id>**
- Get a specific user
- Response: User object

**POST /api/users**
- Create a new user
- Request Body:
  ```json
  {
    "username": "string",
    "email": "string",
    "password": "string"
  }
  ```
- Response: Created user object

**PUT /api/users/<user_id>**
- Update a user
- Request Body (partial): 
  ```json
  {
    "username": "string (optional)",
    "email": "string (optional)",
    "password": "string (optional)"
  }
  ```
- Response: Updated user object

**DELETE /api/users/<user_id>**
- Delete a user
- Response: Success message

### Item Endpoints

**GET /api/items**
- Get all items
- Response: Array of item objects

**GET /api/items/<item_id>**
- Get a specific item
- Response: Item object

**POST /api/items**
- Create a new item
- Request Body:
  ```json
  {
    "name": "string",
    "description": "string (optional)",
    "user_id": "integer"
  }
  ```
- Response: Created item object

**PUT /api/items/<item_id>**
- Update an item
- Request Body (partial):
  ```json
  {
    "name": "string (optional)",
    "description": "string (optional)"
  }
  ```
- Response: Updated item object

**DELETE /api/items/<item_id>**
- Delete an item
- Response: Success message

**GET /api/users/<user_id>/items**
- Get all items for a specific user
- Response: Array of item objects

## Example Usage

### Create a User
```bash
curl -X POST http://localhost:5000/api/users \
  -H "Content-Type: application/json" \
  -d '{
    "username": "john_doe",
    "email": "john@example.com",
    "password": "secure_password"
  }'
```

### Create an Item
```bash
curl -X POST http://localhost:5000/api/items \
  -H "Content-Type: application/json" \
  -d '{
    "name": "My Item",
    "description": "Item description",
    "user_id": 1
  }'
```

### Get User Items
```bash
curl http://localhost:5000/api/users/1/items
```

## Features

- ✅ SQLite database with SQLAlchemy ORM
- ✅ CRUD operations for Users and Items
- ✅ Password hashing (SHA256)
- ✅ User-Item relationship (One-to-Many)
- ✅ CORS support for frontend integration
- ✅ Error handling and validation
- ✅ JSON response format
- ✅ Timestamps for created records

## Configuration

Edit `app.py` to change:
- `SQLALCHEMY_DATABASE_URI` - Database location (default: `sqlite:///acp_database.db`)
- `debug` - Debug mode (default: `True`)
- `host` - Server host (default: `0.0.0.0`)
- `port` - Server port (default: `5000`)

## Notes

- Passwords are hashed using SHA256 for basic security
- For production, use stronger password hashing (bcrypt, argon2)
- CORS is enabled for all origins
- Database file is created in the project root directory
