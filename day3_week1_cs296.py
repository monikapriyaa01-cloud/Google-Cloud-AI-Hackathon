print("===== SMART SHOPPING SYSTEM =====")

customer_name = input("Enter customer name: ")
customer_id = input("Enter customer ID: ")

products = []
prices = []
quantities = []

n = int(input("\nEnter number of products: "))

for i in range(n):
    print("\nProduct", i + 1)

    product_name = input("Enter product name: ")
    price = float(input("Enter product price: "))
    quantity = int(input("Enter quantity: "))

    products.append(product_name)
    prices.append(price)
    quantities.append(quantity)

subtotal = 0

print("\n===== SHOPPING DETAILS =====")

for i in range(n):
    amount = prices[i] * quantities[i]
    subtotal += amount

    print(products[i], "x", quantities[i], "=", amount)

if subtotal >= 5000:
    discount = subtotal * 0.15
elif subtotal >= 3000:
    discount = subtotal * 0.10
elif subtotal >= 1000:
    discount = subtotal * 0.05
else:
    discount = 0

tax = (subtotal - discount) * 0.05
final_amount = subtotal - discount + tax

print("\n===== CUSTOMER INVOICE =====")
print("Customer Name:", customer_name)
print("Customer ID:", customer_id)
print("Subtotal: Rs.", round(subtotal, 2))
print("Discount: Rs.", round(discount, 2))
print("Tax: Rs.", round(tax, 2))
print("Final Amount: Rs.", round(final_amount, 2))

print("\nThank you for shopping!")
