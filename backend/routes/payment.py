from flask import Blueprint, request, jsonify
from models import SessionLocal
import json
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(__file__)))
from payment_config import get_active_config, validate_config

payment_bp = Blueprint("payment", __name__)

@payment_bp.get("/payment/config")
def get_payment_config():
    """
    Get merchant configuration for QR code generation
    """
    try:
        config = get_active_config()
        is_valid, message = validate_config()
        
        # Don't expose sensitive data like API keys
        safe_config = {
            "merchant_id": config["merchant_id"],
            "account_number": config["account_number"],
            "merchant_name": config["merchant_name"],
            "provider": config["provider"],
            "test_mode": config["test_mode"],
            "is_valid": is_valid,
            "message": message,
        }
        
        return jsonify(safe_config)
    except Exception as e:
        return jsonify({
            "error": f"Error fetching payment config: {str(e)}"
        }), 500

@payment_bp.post("/payment/verify")
def verify_payment():
    """
    Verify payment status for QR code payments
    In a real implementation, this would integrate with JazzCash/EasyPaisa APIs
    """
    try:
        data = request.get_json()
        order_id = data.get("orderId")
        amount = data.get("amount")
        
        # In a real implementation, you would:
        # 1. Call the payment provider's API to check payment status
        # 2. Validate the order exists in your database
        # 3. Confirm the amount matches
        
        # For demo purposes, we'll simulate a successful payment
        # In reality, you would implement actual payment gateway integration here
        
        # Simulate payment verification logic
        if not order_id or not amount:
            return jsonify({
                "success": False,
                "message": "Missing required fields"
            }), 400
            
        # In a real system, you would check with the payment provider
        # For demo, we'll assume payment is successful
        return jsonify({
            "success": True,
            "message": "Payment verified successfully",
            "orderId": order_id,
            "amount": amount,
            "transactionId": f"TXN-{order_id.split('-')[-1]}",
            "timestamp": "2023-12-17T10:30:00Z"
        })
        
    except Exception as e:
        return jsonify({
            "success": False,
            "message": f"Error verifying payment: {str(e)}"
        }), 500

@payment_bp.post("/payment/webhook")
def payment_webhook():
    """
    Webhook endpoint for payment providers to notify payment status
    This would be called by JazzCash/EasyPaisa when a payment is completed
    """
    try:
        # Get the webhook payload
        payload = request.get_json()
        
        # In a real implementation, you would:
        # 1. Verify the webhook signature for security
        # 2. Parse the payment status
        # 3. Update the order status in your database
        # 4. Trigger any post-payment actions
        
        print(f"Received payment webhook: {json.dumps(payload, indent=2)}")
        
        # For demo, just acknowledge receipt
        return jsonify({
            "success": True,
            "message": "Webhook received and processed"
        })
        
    except Exception as e:
        return jsonify({
            "success": False,
            "message": f"Error processing webhook: {str(e)}"
        }), 500

@payment_bp.get("/payment/status/<order_id>")
def get_payment_status(order_id):
    """
    Get payment status for a specific order
    """
    try:
        # In a real implementation, you would check your database
        # or call the payment provider's API
        
        # For demo, we'll return a simulated status
        return jsonify({
            "orderId": order_id,
            "status": "completed",  # Could be: pending, completed, failed, cancelled
            "amount": 1500.00,
            "currency": "PKR",
            "provider": "JazzCash",  # or "EasyPaisa"
            "transactionId": f"TXN-{order_id.split('-')[-1]}",
            "timestamp": "2023-12-17T10:30:00Z"
        })
        
    except Exception as e:
        return jsonify({
            "success": False,
            "message": f"Error fetching payment status: {str(e)}"
        }), 500