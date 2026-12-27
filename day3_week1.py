total = 0
n = int(input("Enter number of items: "))

for i in range(n):
    print("\nItem", i + 1)
    name = input("Enter item name: ")
    price = float(input("Enter price: "))
    quantity = int(input("Enter quantity: "))

    amount = price * quantity
    total = total + amount

    print("Item:", name)
    print("Amount:", amount)

if total >= 1000:
    discount = total * 0.10
else:
    discount = 0

final_amount = total - discount

print("\nTotal:", total)
print("Discount:", discount)
print("Final Bill:", final_amount)
