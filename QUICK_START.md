# 🚀 QUICK START GUIDE

## ⚡ Start Using RedStore in 5 Minutes

### Step 1: Start the Server (ALREADY RUNNING)
```bash
cd e:\acp project
python app.py
```
✅ Server running at http://localhost:5000

---

## 🎯 Complete User Journey (Copy & Paste)

### Step 2: Register Account
1. Go to: **http://localhost:5000/account**
2. Click **"Register"** tab
3. Fill in:
   - Username: `testuser123`
   - Email: `testuser@example.com`
   - Password: `password123`
4. Click **"Register"** button
5. ✅ See success message with User ID
6. **Note the User ID** (you'll need it later)

### Step 3: Login
1. On same account page
2. Click **"Login"** tab
3. Enter:
   - Username: `testuser123`
   - Password: `password123`
4. Click **"Login"** button
5. ✅ See success message
6. 🔄 Auto-redirected to Products page

### Step 4: Add Items to Cart
1. On **http://localhost:5000/products** page
2. See 4 sample T-shirts
3. Click **"Add to Cart"** on any product
4. ✅ See success message
5. 🔄 Repeat for 2-3 items

### Step 5: View Cart
1. Click **cart icon** (top right)
2. Go to: **http://localhost:5000/cart**
3. See all items you added
4. See total price calculation
5. Optional: Click "Remove" to delete items

### Step 6: Checkout
1. Click **"Proceed to Checkout"** button
2. Payment form appears
3. Fill in:
   - User ID: (from step 2)
   - Card Type: Select **"Visa"**
   - Card Number: `4532015112830366`
   - Expiry Month: `12`
   - Expiry Year: `2025`
   - CVV: `123`
4. Click **"Complete Purchase"** button
5. ✅ See success message
6. 🔄 Cart clears automatically

---

## 💳 Test Other Card Types

### Mastercard
```
Type: Mastercard
Number: 5425 2330 1010 3442
Expiry: 06/2026
CVV: 456
```

### American Express
```
Type: American Express
Number: 3742 4545 54 00126
Expiry: 08/2025
CVV: 1234
```

### Discover
```
Type: Discover
Number: 6011 6011 6011 6611
Expiry: 03/2027
CVV: 789
```

---

## 🧪 Test Error Handling

Try these to see validation errors:

### Invalid Card Number
```
Number: 0000000000000000
Error: "Card number failed Luhn validation"
```

### Expired Card
```
Expiry Year: 2020
Error: "Card has expired"
```

### Wrong CVV Length
```
CVV: 12 (only 2 digits)
Error: "CVV must be 3 digits"
```

---

## 📍 Quick Links

| Page | URL | Purpose |
|------|-----|---------|
| Home | http://localhost:5000/ | Home page |
| Account | http://localhost:5000/account | Register/Login |
| Products | http://localhost:5000/products | Browse items |
| Cart | http://localhost:5000/cart | Shopping cart |
| **Demo/Guide** | **http://localhost:5000/demo** | **Visual guide** |

---

## 🔐 What's Happening Behind the Scenes

```
Account Page
  ↓
  Register → Creates user in database
  Login → Validates against database
  ↓ (Session stored in browser)

Products Page
  ↓
  Click Add to Cart → Validates demo card → Adds to database cart
  ↓

Cart Page
  ↓
  Loads items from database
  ↓

Checkout
  ↓
  You enter REAL card details
  ↓
  Backend validates:
    ✅ Card format (Visa/MC/Amex/Discover)
    ✅ Luhn algorithm (mathematical check)
    ✅ Expiry date (not expired)
    ✅ CVV length (correct digits)
  ↓
  ✅ Payment approved → Cart clears
```

---

## 💾 Database Storage

Your data is automatically saved to: `instance/acp_database.db`

Contains:
- ✅ Your account info
- ✅ Products
- ✅ Shopping carts
- ✅ Cart items

---

## 🆘 Quick Troubleshooting

### Issue: "Cannot add to cart"
**Solution:** Register and login first (get User ID)

### Issue: "Card validation failed"
**Solution:** Use exact test card numbers above (copy-paste)

### Issue: "User not found"
**Solution:** Check User ID is from YOUR registration

### Issue: "Server won't start"
**Solution:** Port 5000 in use
```bash
# Kill existing process:
taskkill /F /IM python.exe
# Restart: python app.py
```

---

## ✅ Verification Checklist

After following these steps, you should see:

- [ ] Registration successful with User ID
- [ ] Login successful with redirect to products
- [ ] At least 2 items in cart
- [ ] Cart shows correct total with tax
- [ ] Payment form accepts Visa card
- [ ] Success message after payment
- [ ] Cart clears after payment

---

## 📚 For More Information

- **Full System Guide:** SYSTEM_GUIDE.md (in project folder)
- **API Documentation:** README.md
- **Visual Demo:** Visit http://localhost:5000/demo
- **Implementation Details:** IMPLEMENTATION_SUMMARY.md

---

## 🎉 You're All Set!

Your complete e-commerce shopping cart with:
- ✅ User management
- ✅ Product catalog
- ✅ Shopping cart
- ✅ 4 card types support
- ✅ Full validation

**All working and connected to database!**

Enjoy testing! 🛒💳✨
