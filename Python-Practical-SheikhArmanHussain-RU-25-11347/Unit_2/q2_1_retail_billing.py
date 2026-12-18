import math
from datetime import datetime
import billing_utils

inventory = {
    "P101": {"name": "Notebook", "price": 60, "stock": 50, "category": "Stationery"},
    "P102": {"name": "Pen Pack", "price": 120, "stock": 40, "category": "Stationery"},
    "P103": {"name": "USB Drive", "price": 550, "stock": 20, "category": "Electronics"},
    "P104": {"name": "Headphones", "price": 1200, "stock": 15, "category": "Electronics"},
    "P105": {"name": "Water Bottle", "price": 300, "stock": 30, "category": "Lifestyle"},
}

promo_categories = {"Electronics", "Lifestyle"}
cart = []

while True:
    print("\nAvailable Inventory:")
    for code, item in inventory.items():
        print(f"{code}: {item['name']} ({item['category']}) - Rs.{item['price']} [Stock: {item['stock']}]")
    code = input("Enter product code to add (or 'done' to checkout): ").strip().upper()
    if code == "DONE":
        break
    if code not in inventory:
        print("Invalid product code.")
        continue
    qty = int(input("Enter quantity: "))
    if qty <= 0 or qty > inventory[code]["stock"]:
        print("Invalid quantity.")
        continue
    inventory[code]["stock"] -= qty
    cart.append((code, inventory[code]["name"], inventory[code]["category"], inventory[code]["price"], qty))

if cart:
    subtotal = sum(price * qty for _, _, _, price, qty in cart)
    discount = billing_utils.calculate_discount(subtotal)
    taxable = subtotal - discount
    gst = billing_utils.calculate_gst(taxable)
    total = math.ceil(taxable + gst)

    purchased_categories = {cat for _, _, cat, _, _ in cart}
    promo_matched = purchased_categories & promo_categories

    print("\n========== INVOICE ==========")
    print("Date:", datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
    for code, name, cat, price, qty in cart:
        print(f"{name} x {qty} = {billing_utils.format_currency(price * qty)}")
    print("Subtotal:", billing_utils.format_currency(subtotal))
    print("Discount:", billing_utils.format_currency(discount))
    print("GST (18%):", billing_utils.format_currency(gst))
    print("Grand Total (rounded):", billing_utils.format_currency(total))
    print("Purchased Categories:", purchased_categories)
    print("Promo Categories Matched:", promo_matched)
    print("=============================")
else:
    print("Cart is empty.")
