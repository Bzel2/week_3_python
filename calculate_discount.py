def calculate_discount(price, discount_percent):
    """
    Calculate the final price after applying a discount.

    Parameters:
        price (float): The original price of the item.
        discount_percent (float): The discount percentage.

    Returns:
        float: The final price after applying the discount, or the original price if the discount is less than 20%.
    """
    if discount_percent >= 20:
        discount_amount = price * (discount_percent / 100)
        return price - discount_amount
    return price

# Main program loop
while True:
    # Welcome message with options
    print("\nWelcome to Cecil's Discount Calculator!")
    print("1. Calculate Discount")
    print("2. Exit")

    # Get the user's choice
    choice = input("\nEnter your choice (1 or 2): ").strip()

    if choice == '1':
        while True:
            # Prompt the user for input
            try:
                original_price = float(input("\nEnter the original price of the item: "))
                
                # Validate discount percentage input
                while True:
                    discount_percentage = float(input("Enter the discount percentage: "))
                    if 0 <= discount_percentage <= 100:
                        break
                    print("Invalid discount percentage. Please enter a value between 0 and 100.")

                # Validate currency input
                while True:
                    currency = input("Enter the currency denomination (e.g., Ksh, ₦, R, ¥): ").strip()
                    if currency.isalpha() or all(char in "₦¥$€£₹" for char in currency):
                        break
                    print("Invalid currency. Please enter a valid currency denomination (e.g., Ksh, ₦, R, ¥).")

                # Calculate the final price
                final_price = calculate_discount(original_price, discount_percentage)

                # Print the result
                if discount_percentage == 100:
                    print("The final price after applying the discount is: Free. Enjoy your free Product 😭")
                elif discount_percentage >= 20:
                    print(f"The final price after applying the discount is: {currency}{final_price:.2f}")
                else:
                    print(f"No discount applied. The original price is: {currency}{original_price:.2f}")
            except ValueError:
                print("Invalid input. Please enter numeric values for price and discount percentage.")
                continue

            # Ask if the user wants to perform another calculation
            another_calculation = input("\nWould you like to perform another calculation? (yes/no): ").strip().lower()
            if another_calculation == 'no':
                print("Thank you for using Cecil's Discount Calculator!")
                break
    elif choice == '2':
        print("Thank you for using the Discount Calculator. Goodbye!")
        break
    else:
        print("Invalid choice. Please enter 1 or 2.")