# QuickCart Admin Panel Documentation

## Overview
The QuickCart Admin Panel is a comprehensive dashboard for managing the entire QuickCart system. It provides tools for monitoring metrics, managing inventory, tracking transactions, and more.

## Features

### 1. **Authentication System**
- **Sign Up**: Create new admin accounts with email, username, and password
- **Login**: Secure login with email and password
- **Session Management**: Token-based authentication for secure access
- **Logout**: Safe logout functionality

### 2. **Dashboard Metrics (Screen 4)**
Access real-time analytics including:
- **Total Sales**: Cumulative revenue from all completed transactions
- **Daily Transactions**: Number of transactions processed today
- **Low Stock Alerts**: Products with inventory below 10 units
- **Active Users**: Users who made transactions in the last 7 days
- **Visual Charts**: 
  - Pie chart showing sales distribution
  - Bar chart displaying weekly performance

### 3. **Product Inventory Management (Screen 5)**
Comprehensive product management features:
- **View All Products**: Scrollable table showing all products
- **Add Products**: Add new products with:
  - Class ID
  - Product Name
  - Price
  - Stock Quantity
  - Expected Weight
  - Barcode
  - Image URL
- **Edit Products**: Update any product detail
- **Delete Products**: Remove products from inventory
- **Real-time Updates**: Changes reflect immediately in the database

### 4. **Transaction History (Screen 6)**
Track and analyze all transactions:
- **View Transactions**: See all transaction records
- **Search Functionality**: Find transactions by ID
- **Advanced Filtering**: Sort by:
  - Date (Newest/Oldest First)
  - Amount (High to Low / Low to High)
- **Transaction Details**:
  - Transaction ID
  - Total Amount
  - Payment Method
  - Payment Status (Completed/Pending/Failed)

### 5. **Help & Assistance**
Access documentation and support resources

## Navigation

### Admin Menu
Access the menu from any admin screen (hamburger icon in top-right):
- **Assistance**: Help and documentation
- **Record Metrics**: View analytics dashboard
- **Product Inventory**: Manage products
- **Transaction History**: View transactions
- **Logout**: Exit admin panel

## Getting Started

### For Backend

1. **Install Dependencies**
```bash
cd backend
pip install -r requirements.txt
```

2. **Run Migration (if needed)**
```bash
python migrate_admin.py
```

3. **Start Backend Server**
```bash
python app.py
```
Backend runs at: `http://localhost:5000`

### For Frontend

1. **Install Dependencies**
```bash
cd front
npm install
```

2. **Start Development Server**
```bash
npm start
```
Frontend runs at: `http://localhost:3000`

## Admin Routes

| Route | Screen | Description |
|-------|--------|-------------|
| `/admin` | Admin1 | Home screen with Login/Signup options |
| `/admin/login` | Admin2 | Admin login page |
| `/admin/signup` | Admin3 | Admin registration page |
| `/admin/dashboard` | Admin4 | Metrics and analytics dashboard |
| `/admin/inventory` | Admin5 | Product inventory management |
| `/admin/transactions` | Admin6 | Transaction history viewer |
| `/admin/assistance` | - | Help and support page |

## API Endpoints

### Authentication
- `POST /api/admin/signup` - Create admin account
- `POST /api/admin/login` - Login to admin account
- `POST /api/admin/logout` - Logout from admin account
- `GET /api/admin/verify` - Verify admin token

### Dashboard
- `GET /api/admin/metrics` - Fetch dashboard metrics and charts

### Products
- `GET /api/admin/products` - Get all products
- `POST /api/admin/products` - Add new product
- `PUT /api/admin/products/<id>` - Update product
- `DELETE /api/admin/products/<id>` - Delete product

### Transactions
- `GET /api/admin/transactions` - Get all transactions (with search and sort)

## Design Specifications

### Color Scheme
- **Primary Blue**: `#003d5c` - Top/bottom bars, buttons
- **Secondary Yellow**: `#ffefc8` - Buttons, accents, section bars
- **Background**: `#f5f5dc` - Main background color
- **White**: `#fff` - Cards, tables

### Screen Components
- **Top Blue Bar**: Logo on left, menu icon on right
- **Yellow Section Bar**: Back arrow and page title
- **Bottom Blue Bar**: Fixed at bottom of screen
- **Admin Menu**: Slide-out menu from right side

## Security Features
- Password hashing using Werkzeug's security utilities
- Token-based session management
- Protected API routes requiring authentication
- Input validation on all forms

## Database Schema

### Admin Table
```sql
CREATE TABLE admins (
    id INTEGER PRIMARY KEY,
    email VARCHAR(120) UNIQUE NOT NULL,
    username VARCHAR(80) UNIQUE NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    is_active BOOLEAN DEFAULT TRUE
);
```

## Trained Products (Available in Inventory)

The system is trained to detect the following 25 products:

1. Bisconni Chocolate Chip Cookies 46.8gm
2. Coca Cola Can 250ml
3. Colgate Maximum Cavity Protection 75gm
4. Fanta 500ml
5. Fresher Guava Nectar 500ml
6. Fruita Vitals Red Grapes 200ml
7. Islamabad Tea 238gm
8. Kolson Slanty Jalapeno 18gm
9. Kurkure Chutney Chaska 62gm
10. LU Candi Biscuit 60gm
11. LU Oreo Biscuit 19gm
12. LU Prince Biscuit 55.2gm
13. Lays Masala 34gm
14. Lays Wavy Mexican Chili 34gm
15. Lifebuoy Total Protect Soap 96gm
16. Lipton Yellow Label Tea 95gm
17. Meezan Ultra Rich Tea 190gm
18. Peek Freans Sooper Biscuit 13.2gm
19. Safeguard Bar Soap Pure White 175gm
20. Shezan Apple 250ml
21. Sunsilk Shampoo Soft - Smooth 160ml
22. Super Crisp BBQ 30gm
23. Supreme Tea 95gm
24. Tapal Danedar 95gm
25. Vaseline Healthy White Lotion 100ml

## Troubleshooting

### Common Issues

1. **Cannot login/signup**
   - Ensure backend server is running
   - Check database connection
   - Verify API endpoints are accessible

2. **Metrics not loading**
   - Check admin authentication token
   - Verify database has transaction data
   - Check browser console for errors

3. **Products not appearing**
   - Run `python init_db.py` to seed database
   - Verify database connection
   - Check API response in network tab

4. **Charts not displaying**
   - Ensure there's transaction data in database
   - Check metrics API response
   - Verify chart calculation logic

## Best Practices

1. **Regular Backups**: Backup database regularly
2. **Monitor Stock**: Check low stock alerts daily
3. **Review Transactions**: Monitor for unusual patterns
4. **Update Products**: Keep prices and inventory current
5. **Secure Credentials**: Use strong passwords for admin accounts

## Future Enhancements

Potential features for future versions:
- Multi-admin role management (Super Admin, Manager, Viewer)
- Email notifications for low stock
- Advanced analytics with date range filters
- Export reports as PDF/CSV
- Product image upload functionality
- Bulk product import/export
- Real-time notifications
- Sales forecasting

## Support

For technical support or feature requests, contact the development team or refer to the main project documentation.

---

**Version**: 1.0.0  
**Last Updated**: December 2025  
**License**: Proprietary
