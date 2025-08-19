def calculate_discount(price, discount_percent):
    """
    Calculates the final price after applying a discount if discount_percent >= 20.
    Otherwise, returns the original price.
    """
    if discount_percent >= 20:
        discount_amount = price * (discount_percent / 100)
        final_price = price - discount_amount
        return final_price, discount_amount
    else:
        return price, 0


# Prompt the user for input
try:
    price = float(input("Enter the original price of the item: "))
    discount_percent = float(input("Enter the discount percentage: "))

    # Calculate the final price and discount amount
    final_price, discount_amount = calculate_discount(price, discount_percent)

    # Display the result
    if discount_percent >= 20:
        print(f"Discount applied! You saved: {discount_amount:.2f}")
        print(f"The final price is: {final_price:.2f}")
    else:
        print(f"No discount applied. The price remains: {final_price:.2f}")

except ValueError:
    print("Invalid input! Please enter numeric values for price and discount.")
