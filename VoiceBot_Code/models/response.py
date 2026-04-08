RESPONSES = {
    "order_status": "Your order is currently being processed.",
    "cancel_order": "Your order has been cancelled successfully.",
    "refund_request": "Your refund request has been initiated.",
    "subscription_issue": "Please check your subscription details in your account.",
    "payment_issue": "There seems to be a payment issue. Please try again.",
    "delivery_delay": "Your delivery has been delayed. We apologize.",
    "product_info": "You can find product details on our website.",
    "account_help": "Please visit account settings for assistance.",
    "complaint": "We are sorry for the inconvenience. Your complaint is registered.",
    "greeting": "Hello! How can I assist you today?"
}

def generate_response(intent):
    return RESPONSES.get(intent, "Sorry, I didn't understand your request.")