shopping_cart = {}
print("--- Simple Shopping System ---")
while True:
    item = input("Enter item name (or type 'done' to finish): ")
    if item.lower() == 'done':
        break
    price = float(input(f"Enter price for {item}: "))
    shopping_cart[item] = price
total_price = sum(shopping_cart.values())
discount = 0
if total_price > 500:
    discount = total_price * 0.10
final_amount = total_price - discount
print("\n--- Final Bill ---")
for product, cost in shopping_cart.items():
    print(f"{product}: {cost} TK")
print("-" * 25)
print(f"Total Bill: {total_price} TK")
print(f"Discount: {discount} TK")
print(f"Final Payable Amount: {final_amount} TK")
print("--- Thank You ---")