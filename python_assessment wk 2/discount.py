# Ask the user for product details
product = input("Enter the product name: ")
price = float(input("Enter the product price: "))

# Apply discount based on price
if price > 10000:
    discounted_price = price - (price * 0.20)
elif 5000 <= price <= 10000:
    discounted_price = price - (price * 0.10)
else:
    discounted_price = price  # No discount

# Display the result
print(f"The {product} now costs {discounted_price:.2f} KES after discount.")
