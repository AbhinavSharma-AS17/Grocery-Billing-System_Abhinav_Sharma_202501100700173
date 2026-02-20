item1 = float(input("Enter price of item 1: $"))
item2 = float(input("Enter price of item 2: $"))
item3 = float(input("Enter price of item 3: $"))

# Calculate total cost
total = item1 + item2 + item3

# Apply discount if total exceeds $50
if total > 50:
    discount = total * 0.10
else:
    discount = 0

# Final payable amount
final_amount = total - discount

# Formatted output
print("\n----- BILL DETAILS -----")
print(f"Total Cost           : ${total:.2f}")
print(f"Discount (10%)       : ${discount:.2f}")
print(f"Final Payable Amount : ${final_amount:.2f}")