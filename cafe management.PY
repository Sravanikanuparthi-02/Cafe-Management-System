# Define the menu of the cafe
menu = {
    "Pizza": 150,
    "Burger": 80,
    "Pasta": 120,
    "Coffee": 50,
    "Salad": 90,
    "Tea": 30
}

def cafe_management():
    print("----- Welcome to Pythonic Cafe -----")
    
    # Display the Menu
    print("\nMenu Card:")
    print("Item      | Price")
    print("------------------")
    for item, price in menu.items():
        print(f"{item:10} | Rs.{price}")
    
    total_bill = 0
    order_items = []

    while True:
        item_ordered = input("\nEnter the name of the item you want to order: ").capitalize()
        
        if item_ordered in menu:
            total_bill += menu[item_ordered]
            order_items.append(item_ordered)
            print(f"Added {item_ordered} to your order.")
        else:
            print(f"Sorry, {item_ordered} is not on the menu.")

        another_order = input("Do you want to add another item? (yes/no): ").lower()
        if another_order != 'yes':
            break

    # Display Receipt
    print("\n--- Final Receipt ---")
    if order_items:
        for i, item in enumerate(order_items, 1):
            print(f"{i}. {item:10} - Rs.{menu[item]}")
        print("----------------------")
        print(f"Total Amount to Pay: Rs.{total_bill}")
    else:
        print("No items ordered.")
    
    print("Thank you for visiting!")

if __name__ == "__main__":
    cafe_management()