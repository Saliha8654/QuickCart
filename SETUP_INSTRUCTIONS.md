# QuickCart Setup Instructions

## Overview
This document contains the setup steps to run your QuickCart Smart Self-Checkout System with object detection integrated.

## What Has Been Updated

### Backend Changes:
1. **Database Models** (`models.py`):
   - Added `inventory` column to Products table (tracks stock levels)
   - Added `image_url` column to Products table
   - Added `weight_verified` column to CartItem table
   - Added `total_amount`, `payment_method`, `payment_status` to Transactions table

2. **Product Initialization** (`init_db.py`):
   - Automatically loads all 25 products from `data.yaml`
   - Sets realistic prices and weights for each product
   - Initializes inventory to 100 units per product

3. **API Routes Enhanced**:
   - **Cart Routes** (`routes/cart.py`):
     - Inventory checking before adding items
     - Prevent adding more than available stock
     - New `/cart/checkout` endpoint that finalizes purchase and deducts inventory
   
   - **Detection Routes** (`routes/detect.py`):
     - New `/camera/start` - Initialize webcam
     - New `/camera/stop` - Stop webcam
     - New `/camera/stream` - Stream video feed (MJPEG)
     - New `/camera/detect` - Capture frame and run AI detection
   
   - **Products Routes** (`routes/products.py`):
     - Returns inventory and image_url in product listings

4. **Requirements** (`requirements.txt`):
   - Added `opencv-python==4.8.0` for camera access
   - Added `pyyaml==6.0` for loading data.yaml

### Frontend Changes:
1. **HF2.jsx (Detection Screen)**:
   - **Live Camera Integration**: Uses browser's `getUserMedia` to access your laptop camera
   - **Real-time Detection**: Captures frames every 2 seconds and sends to backend for AI detection
   - **Auto-add Detected Items**: Automatically adds detected products to the list
   - **Dynamic Quantity Management**: Adjust quantities with +/- buttons
   - **Backend Integration**: Sends all items to cart API before checkout

2. **HF4.jsx (Product Confirmation)**:
   - **Fetches Cart from Backend**: Loads real cart data from database
   - **Dynamic Inventory Updates**: Updates inventory when quantity changes
   - **Real-time Price Calculation**: Subtotal, tax (10%), and total
   - **Remove Items**: Delete items from cart
   - **Inventory Validation**: Shows error if trying to add more than available stock

## Setup Steps

### Step 1: Install Backend Dependencies
```bash
cd backend
.venv\Scripts\activate
pip install -r requirements.txt
```

### Step 2: Install Frontend Dependencies
```bash
cd front
npm install axios
```

### Step 3: Initialize Database
The database will auto-initialize when you start the backend, but you can manually run:
```bash
cd backend
.venv\Scripts\activate
python init_db.py
```

This will:
- Create all tables (products, cart, transactions)
- Load 25 products from `data.yaml`
- Set prices and weights
- Set inventory to 100 for each product

### Step 4: Start Backend Server
```bash
cd backend
.venv\Scripts\activate
python app.py
```

Expected output:
```
🚀 Starting QuickCart backend server...
🔍 Loading AI detection model at startup...
📦 Loading YOLO model from: backend\models\best.pt
✅ YOLO model loaded successfully!
✅ Loading 25 products from data.yaml...
✅ Successfully added 25 products to database!
 * Running on http://127.0.0.1:5000
```

### Step 5: Start Frontend
```bash
cd front
npm start
```

The app will open at `http://localhost:3000`

## How It Works

### Object Detection Flow:
1. User navigates to **HF2 (Detect Items)** screen
2. Camera automatically starts and shows live feed
3. Every 2 seconds, the system:
   - Captures current frame
   - Sends to backend `/api/detect` endpoint
   - YOLO model detects products
   - Matches detected class_id with product database
   - Returns product details (name, price, inventory)
4. Detected items appear in the "Detected Items" list
5. User can adjust quantities using +/- buttons
6. Click "Proceed to Checkout" → items are added to cart via API

### Cart & Inventory Flow:
1. Items added to cart via `POST /api/cart`
2. Backend checks inventory availability
3. On **HF4 (Product Confirmation)**:
   - Fetches cart from `GET /api/cart`
   - Shows all items with current quantities
   - User can increase/decrease quantities (inventory checked)
   - User can remove items
4. When proceeding to payment:
   - `POST /api/cart/checkout` finalizes the transaction
   - Deducts quantities from inventory
   - Creates transaction log
   - Clears cart

### Database Tables Updated:
- **products**: Stores all 25 products with prices, weights, and inventory
- **cart**: Temporary storage for items being purchased
- **transactions**: Logs completed purchases with details

## Camera Permissions
When you first access the detection screen, your browser will ask for camera permissions. Click **Allow** to enable object detection.

## Testing Object Detection
1. Start backend and frontend
2. Navigate to detection screen
3. Place one of your trained objects (from the 25 product classes) in front of the camera
4. Wait 2 seconds for auto-detection
5. The item should appear in "Detected Items" list with correct name and price

## Products Loaded
Your system now has these 25 products with realistic prices (in PKR):
1. Bisconni Chocolate Chip Cookies 46.8gm - Rs. 15
2. Coca Cola Can 250ml - Rs. 50
3. Colgate Maximum Cavity Protection 75gm - Rs. 120
4. Fanta 500ml - Rs. 80
... (and 21 more)

## Next Steps
After confirming detection works:
- Add weight verification integration (HF5)
- Add payment processing (HF6)
- Add receipt generation (HF7)
- Add admin dashboard for inventory management

## Troubleshooting

### Camera not working:
- Check browser permissions
- Ensure no other app is using the camera
- Try Chrome/Edge browser (best compatibility)

### Detection not happening:
- Check backend console for errors
- Verify model file exists at `backend/models/best.pt`
- Check CORS is enabled (should be by default)

### Inventory errors:
- Run `python init_db.py` to reset database
- Check backend console for SQL errors

## API Endpoints Available

### Products:
- `GET /api/products` - List all products
- `GET /api/products?q=cola` - Search products
- `POST /api/products` - Add new product

### Cart:
- `GET /api/cart` - Get current cart
- `POST /api/cart` - Add item to cart
- `PATCH /api/cart/{id}` - Update quantity
- `DELETE /api/cart/{id}` - Remove item
- `DELETE /api/cart` - Clear cart
- `POST /api/cart/checkout` - Finalize and update inventory

### Detection:
- `POST /api/detect` - Detect from uploaded image
- `GET /api/camera/start` - Start camera
- `GET /api/camera/stop` - Stop camera
- `GET /api/camera/stream` - Video stream
- `POST /api/camera/detect` - Detect from live camera

---

**Ready to test! Start both servers and navigate to the detection screen.**
