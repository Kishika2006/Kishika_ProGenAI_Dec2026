# Q3 - Online Shopping Discount Eligibility

order_amount = float(input("Enter your order amount (₹): "))
membership = input("Are you a member? (yes/no): ").strip().lower()

# Validate the order amount
if order_amount < 0 or order_amount > 100000:
    print("\nInvalid Order Amount!")

elif membership not in ("yes", "no"):
    print("\nInvalid Membership Status! Please enter yes or no.")

else:
    discount_percentage = 0

    # Determine discount eligibility
    if order_amount >= 5000:
        discount_percentage = 15

    elif order_amount >= 2000 and membership == "yes":
        discount_percentage = 10

    discount_amount = order_amount * discount_percentage / 100
    final_amount = order_amount - discount_amount

    # Display shopping summary
    print("\n========== SHOPPING SUMMARY ==========")
    print(f"Original Amount     : ₹{order_amount:.2f}")
    print(f"Discount Percentage : {discount_percentage}%")
    print(f"Discount Amount     : ₹{discount_amount:.2f}")
    print(f"Final Payable       : ₹{final_amount:.2f}")

    if discount_percentage > 0:
        print("Eligibility Status  : Eligible for discount")
    else:
        print("Eligibility Status  : Not eligible for discount")

    print("======================================")