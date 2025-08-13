# Function to calculate final price after discount
def calculate_discount(price, discount_percent):
    """
    Calculate final price after applying discount.
    Only apply discount if discount_percent >= 20.
    """
    if discount_percent >= 20:
        # Apply discount
        discount_amount = (discount_percent / 100) * price
        final_price = price - discount_amount
        return final_price
    else:
        # No discount applied
        return price

# Prompt the user for input
try:
    original_price = float(input("Enter the original price: "))
    discount_percentage = float(input("Enter the discount percentage: "))

    # Calculate final price
    final_amount = calculate_discount(original_price, discount_percentage)

    # Display the result
    if discount_percentage >= 20:
        print(f"Final price after {discount_percentage}% discount: {final_amount:.2f}")
    else:
        print(f"No discount applied. Final price: {final_amount:.2f}")

except ValueError:
    print("Please enter valid numeric values for price and discount.")