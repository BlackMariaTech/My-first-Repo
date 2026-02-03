Menu = {
    "Latte": 4.50,
    "espresso": 3.00,
    "cold brew": 4.00,
    "mocha": 5.00,
}
Reciept = { 
    "customer": "",
    "items": [],
    "total": 0.0

}

customer_name = input("Please enter your name: ")
Reciept["customer"] = customer_name
while True:
    item = input("Enter item name to add to cart or 'done' to finish: ")
    if item.lower() == 'done':
        break
    elif item in Menu:
        Reciept["items"].append(item)
        Reciept["total"] += Menu[item]
        print(f"Added {item} - ${Menu[item]:.2f}")
    else:
        print("Item not found in menu.")

print("\n--- Receipt ---")
print(f"Hello : {Reciept['customer']}")
for item in Reciept["items"]:
    print(f"{item}: ${Menu[item]:.2f}")
print(f"Total: ${Reciept['total']:.2f}")    