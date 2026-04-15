import random
 
def process_order(customer_id, product_id, quantity, payment_method):
 
    valid_payments = ['paypal', 'credit_card', 'debit_card']
 
    if payment_method not in valid_payments:

        raise ValueError("Invalid payment method.")
 
    if quantity <= 0 or quantity > 100:

        raise ValueError("Quantity must be between 1 and 100.")
 
    return {

        'order_id': random.randint(1, 1000000),

        'customer_id': customer_id,

        'product_id': product_id,

        'quantity': quantity,

        'payment_method': payment_method,

        'status': 'confirmed'

    }
 