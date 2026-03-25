# Add to Cart with Card Payment - Complete System Guide

## System Overview

The application now has a fully integrated shopping cart system with multi-card type payment support. Here's how to use it:

---

## 1. ACCOUNT MANAGEMENT (Backend Connected)

### Registration
1. Go to Account page
2. Click "Register" tab
3. Fill in:
   - Username
   - Email
   - Password (min 6 characters)
4. Click "Register"
5. User is created in database with unique ID
6. Auto-redirects to login

### Login
1. Go to Account page
2. Click "Login" tab
3. Enter Username and Password
4. Click "Login"
5. User ID and username saved to localStorage
6. Redirects to Products page

---

## 2. PRODUCTS PAGE (Database Connected)

### Adding Items to Cart
1. Go to Products page
2. Browse available products (4 sample items)
3. Click "Add to Cart" button on any product
4. System validates user (prompts for User ID if not logged in)
5. Item is added to database cart

### Features:
- Success/Error messages
- Uses demo Visa card for initial add (validates card format)
- Items stored in Cart database table

---

## 3. SHOPPING CART (Full Backend Integration)

### View Cart
1. Click Cart icon in navbar
2. Page loads items from database
3. Shows:
   - Product names and quantity
   - Subtotal, Tax (10%), Total
   - Remove buttons for each item

### Features:
- Real-time cart calculation
- Remove items functionality
- Clear cart button

---

## 4. PAYMENT & CHECKOUT (Full Card Validation)

### Supported Card Types:
1. **Visa** - Starts with 4, 16 digits
2. **Mastercard** - Starts with 51-55, 16 digits
3. **American Express** - Starts with 34/37, 15 digits
4. **Discover** - Starts with 6011/65, 16 digits

### Test Cards:
```
VISA:
Card Number: 4532015112830366
Expiry: 12/2025
CVV: 123

MASTERCARD:
Card Number: 5425233010103442
Expiry: 6/2026
CVV: 456

AMERICAN EXPRESS:
Card Number: 374245455400126
Expiry: 8/2025
CVV: 1234

DISCOVER:
Card Number: 6011601160116611
Expiry: 3/2027
CVV: 789
```

### Checkout Process:
1. Click "Proceed to Checkout" button
2. Payment form appears with fields:
   - User ID
   - Card Type (dropdown)
   - Card Number
   - Expiry Month (1-12)
   - Expiry Year
   - CVV
3. Enter card details
4. Click "Complete Purchase"
5. System validates:
   - Card format matches selected type
   - Luhn algorithm check (card validity)
   - Expiry date (not expired)
   - CVV length (3 digits for Visa/MC/Discover, 4 for Amex)

### Payment Validation Errors:
```
❌ Card number does not match Visa format
❌ Card has expired
❌ CVV must be 3 digits (AmEx 4 digits)
❌ Card number failed Luhn validation
```

### Success Response:
```
✅ Payment successful! Order placed.
   - Card Type: VISA
   - Last 4 digits: 0366
   - Status: APPROVED
   - Cart automatically cleared
```

---

## 5. DATABASE STRUCTURE

### Users Table
```
- id (Primary Key)
- username (Unique)
- email (Unique)
- password (Hashed)
- created_at
```

### Items Table
```
- id (Primary Key)
- name
- description
- user_id (Foreign Key)
- created_at
```

### Carts Table
```
- id (Primary Key)
- user_id (Foreign Key)
- created_at
- updated_at
```

### CartItems Table
```
- id (Primary Key)
- cart_id (Foreign Key)
- item_id (Foreign Key)
- quantity
- created_at
```

---

## 6. API ENDPOINTS

### User Management
```
POST /api/users                    - Create user (Register)
GET /api/users                     - Get all users (Login validation)
GET /api/users/<id>               - Get specific user
PUT /api/users/<id>               - Update user
DELETE /api/users/<id>            - Delete user
```

### Items
```
POST /api/items                    - Create item
GET /api/items                     - Get all items
GET /api/items/<id>               - Get specific item
PUT /api/items/<id>               - Update item
DELETE /api/items/<id>            - Delete item
GET /api/users/<id>/items         - Get user's items
```

### Cart Operations (Backend Connected)
```
POST /api/add-to-cart              - Add item to cart with card validation
GET /api/cart/<user_id>           - View cart items
DELETE /api/cart/<user_id>/items/<item_id>  - Remove item from cart
DELETE /api/cart/<user_id>/clear  - Clear entire cart
```

---

## 7. CARD VALIDATION FLOW

```
User enters card details
    ↓
Format validation (Visa/MC/Amex/Discover pattern)
    ↓
Luhn algorithm check (card authenticity)
    ↓
Expiry date validation (not expired)
    ↓
CVV validation (correct length for card type)
    ↓
✅ APPROVED - Item added to cart, payment confirmed
```

---

## 8. DATA FLOW DIAGRAM

```
PRODUCTS PAGE
  ↓
  User clicks "Add to Cart"
  ↓
  Frontend sends: user_id, item_id, quantity + demo card
  ↓
  Backend validates card format
  ↓
  Creates/Updates Cart in database
  ↓
  Adds CartItem record
  ↓
  Returns success response
  ↓

CART PAGE
  ↓
  Frontend loads: GET /api/cart/{user_id}
  ↓
  Backend retrieves cart items from database
  ↓
  Displays items with remove buttons
  ↓

CHECKOUT
  ↓
  User enters actual card details
  ↓
  Frontend validates format locally
  ↓
  Sends to: POST /api/add-to-cart with real card
  ↓
  Backend validates card completely
  ↓
  If valid: Confirms purchase
  ↓
  Clears cart: DELETE /api/cart/{user_id}/clear
  ↓
  ✅ Order Complete
```

---

## 9. LOCAL STORAGE (Browser)

The application stores in localStorage:
```
userId       - Current logged-in user ID
username     - Current user's username
email        - Current user's email
```

This allows:
- Auto-filling user ID in checkout
- Persistent login across pages
- Cart association with user

---

## 10. TESTING THE COMPLETE FLOW

### Step 1: Create Account
1. Go to /account
2. Click Register
3. Fill: username, email, password
4. Click Register
5. Note the User ID displayed

### Step 2: Login
1. Click Login tab
2. Enter same username/password
3. Click Login
4. Get redirected to products

### Step 3: Add to Cart
1. On Products page
2. Click "Add to Cart" for any item
3. See success message
4. Repeat for multiple items

### Step 4: Checkout
1. Go to Cart page
2. Click "Proceed to Checkout"
3. Payment form appears
4. Enter test card details:
   - User ID: (from registration)
   - Card Type: Visa (or others)
   - Card Number: 4532015112830366
   - Expiry: 12/2025
   - CVV: 123
5. Click "Complete Purchase"
6. See success message
7. Cart clears automatically

### Step 5: Verify Error Handling
1. Try invalid card: 0000000000000000
2. See error: "Card number failed Luhn validation"
3. Try expired card: set year to 2020
4. See error: "Card has expired"
5. Try wrong CVV length
6. See error message

---

## 11. FEATURES IMPLEMENTED

✅ User Registration (Backend)
✅ User Login (Backend)
✅ Multiple Card Types Support (Visa, MC, AmEx, Discover)
✅ Card Format Validation (Luhn Algorithm)
✅ Expiry Date Validation
✅ CVV Validation
✅ Shopping Cart Database
✅ Add to Cart with Validation
✅ Remove Items from Cart
✅ Clear Cart
✅ Payment Processing
✅ Error Handling
✅ Success Messages
✅ LocalStorage for User Session
✅ Responsive Design

---

## 12. ERROR MESSAGES & TROUBLESHOOTING

| Error | Cause | Solution |
|-------|-------|----------|
| User not found | User ID doesn't exist | Register first, use correct User ID |
| Item not found | Item ID doesn't exist | Use valid item IDs (1-4 for samples) |
| Card validation failed | Invalid card number | Use test card numbers provided |
| Card has expired | Expiry year in past | Use 2025 or later for expiry year |
| CVV validation failed | Wrong CVV length | Use 3 digits (4 for AmEx) |
| Missing required fields | Incomplete form | Fill all fields before submitting |

---

## 13. RUNNING THE APPLICATION

### Start Server:
```bash
cd e:\acp project
python app.py
```

Server runs on: http://localhost:5000

### Access Pages:
- Home: http://localhost:5000/
- Account: http://localhost:5000/account
- Products: http://localhost:5000/products
- Cart: http://localhost:5000/cart

---

## 14. BACKEND ENDPOINTS SUMMARY

All requests should include `Content-Type: application/json`

### Add to Cart (Most Important)
```
POST /api/add-to-cart
Content-Type: application/json

{
    "user_id": 1,
    "item_id": 1,
    "quantity": 1,
    "card_type": "visa",
    "card_details": {
        "card_number": "4532015112830366",
        "expiry_month": 12,
        "expiry_year": 2025,
        "cvv": "123"
    }
}

Response (Success):
{
    "success": true,
    "message": "Item added to cart successfully",
    "cart": {
        "cart_id": 1,
        "user_id": 1,
        "item": {
            "item_id": 1,
            "name": "Red Printed T-Shirt",
            "description": "Quality red printed t-shirt"
        },
        "quantity": 1
    },
    "card_info": {
        "card_type": "VISA",
        "last_four": "0366",
        "status": "APPROVED"
    }
}
```

---

**System Fully Integrated with Backend API and Database!** ✅
