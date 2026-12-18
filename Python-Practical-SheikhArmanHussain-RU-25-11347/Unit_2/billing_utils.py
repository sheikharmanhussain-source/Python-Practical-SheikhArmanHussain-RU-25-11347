def calculate_discount(subtotal):
    if subtotal >= 2000:
        return subtotal * 0.15
    elif subtotal >= 1000:
        return subtotal * 0.10
    elif subtotal >= 500:
        return subtotal * 0.05
    return 0.0

def calculate_gst(amount, rate=0.18):
    return amount * rate

def format_currency(value):
    return f"Rs. {value:.2f}"
