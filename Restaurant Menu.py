menu = {
    'Pizza': 40,
    'Pasta': 50,
    'Burger': 60,
    'Salad': 70,
    'Cold Coffee': 100,
    'Sandwich':80,
    'Mojito':120,
    'Brownie':110,
    'ChocoLava Cake':150,
    'Ice Cream':50,
    'Waffles':130,
}

print("=" * 35)
print("   WELCOME TO HRISHI'S RESTAURANT")
print("=" * 35)

# Display menu
print("\n📋 AVAILABLE ITEMS:")
print("-" * 20)
for item, price in menu.items():
    print(f"  {item:<10} - Rs. {price}")
print("-" * 20)

order = []
order_total = 0

# Keep ordering until customer says no
while True:
    item = input("\nEnter item name to order: ").strip().title()

    if item in menu:
        order.append(item)
        order_total += menu[item]
        print(f"✅ '{item}' added to your order.")
    else:
        print(f"❌ '{item}' is not available. Please choose from the menu.")
        continue  # Ask again without offering to stop

    another = input("Add another item? (Yes/No): ").strip().lower()
    if another != 'yes':
        break

# Print receipt
print("\n" + "=" * 35)
print("         YOUR ORDER RECEIPT")
print("=" * 35)
for item in order:
    print(f"  {item:<15} - Rs. {menu[item]}")
print("-" * 35)
print(f"  {'TOTAL':<15} - Rs. {order_total}")
print("=" * 35)
print("THANK YOU, VISIT AGAIN!😊")