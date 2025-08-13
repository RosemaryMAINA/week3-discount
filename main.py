# Week 3 Assignment: calculate_discount

def calculate_discount(price, discount_percent):
    """Return final price after discount IF discount >= 20%, else original price."""
    if discount_percent >= 20:
        final = price * (1 - discount_percent / 100)
        return round(final, 2)
    return round(price, 2)

# ---- user interaction ----
try:
    price_input = float(input("Enter the original price: "))
    discount_input = float(input("Enter the discount percentage: "))

    final_price = calculate_discount(price_input, discount_input)

    if discount_input >= 20:
        print(f"Final price after discount: {final_price}")
    else:
        print(f"No discount applied. Original price: {final_price}")
except ValueError:
    print("Please enter valid numbers for price and discount.")
