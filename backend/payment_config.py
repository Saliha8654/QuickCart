"""
Payment Gateway Configuration for JazzCash/EasyPaisa

IMPORTANT: Update these settings with your actual merchant account details before going to production!

To get merchant account credentials:
1. JazzCash: Register at https://www.jazzcash.com.pk/merchants/
2. EasyPaisa: Register at https://easypaisa.com.pk/appv3/business-solutions/

After registration, you'll receive:
- Merchant ID
- API Key/Secret
- Account Number
- Callback URL
"""

# ==========================
# MERCHANT ACCOUNT SETTINGS
# ==========================

# Your business/store name
MERCHANT_NAME = "QuickCart Store"

# Choose payment provider: "JAZZCASH" or "EASYPAISA"
PAYMENT_PROVIDER = "JAZZCASH"

# JazzCash Configuration
JAZZCASH_CONFIG = {
    "merchant_id": "YOUR_JAZZCASH_MERCHANT_ID",        # Replace with your actual Merchant ID
    "account_number": "03001234567",                    # Replace with your JazzCash account number
    "api_key": "YOUR_JAZZCASH_API_KEY",                # Replace with your API Key
    "api_secret": "YOUR_JAZZCASH_API_SECRET",          # Replace with your API Secret
    "callback_url": "http://localhost:5000/api/payment/webhook",
    "return_url": "http://localhost:3000/receipt",
}

# EasyPaisa Configuration
EASYPAISA_CONFIG = {
    "merchant_id": "YOUR_EASYPAISA_MERCHANT_ID",       # Replace with your actual Merchant ID
    "account_number": "03001234567",                    # Replace with your EasyPaisa account number
    "api_key": "YOUR_EASYPAISA_API_KEY",               # Replace with your API Key
    "api_secret": "YOUR_EASYPAISA_API_SECRET",         # Replace with your API Secret
    "callback_url": "http://localhost:5000/api/payment/webhook",
    "return_url": "http://localhost:3000/receipt",
}

# ==========================
# QR CODE SETTINGS
# ==========================

# QR Code expiration time (in seconds)
QR_CODE_EXPIRY = 300  # 5 minutes

# Currency
CURRENCY = "PKR"

# ==========================
# SECURITY SETTINGS
# ==========================

# Enable/Disable test mode (use test credentials)
TEST_MODE = True

# Test credentials (for development only)
TEST_MERCHANT_ID = "QUICKCART-TEST-001"
TEST_ACCOUNT_NUMBER = "03001234567"

# ==========================
# HELPER FUNCTIONS
# ==========================

def get_active_config():
    """Get the active payment provider configuration"""
    if TEST_MODE:
        return {
            "merchant_id": TEST_MERCHANT_ID,
            "account_number": TEST_ACCOUNT_NUMBER,
            "merchant_name": MERCHANT_NAME,
            "provider": PAYMENT_PROVIDER,
            "test_mode": True,
        }
    
    if PAYMENT_PROVIDER == "JAZZCASH":
        return {
            **JAZZCASH_CONFIG,
            "merchant_name": MERCHANT_NAME,
            "provider": "JAZZCASH",
            "test_mode": False,
        }
    else:
        return {
            **EASYPAISA_CONFIG,
            "merchant_name": MERCHANT_NAME,
            "provider": "EASYPAISA",
            "test_mode": False,
        }

def validate_config():
    """Validate that merchant credentials are configured"""
    config = get_active_config()
    
    if config["test_mode"]:
        return True, "Running in TEST MODE"
    
    # Check if default values are still being used
    if "YOUR_" in config["merchant_id"]:
        return False, "Merchant ID not configured. Please update payment_config.py"
    
    if "YOUR_" in config.get("api_key", ""):
        return False, "API Key not configured. Please update payment_config.py"
    
    return True, "Configuration valid"
