"""
=================================================================
Name:       Finnegan Sutherland
section:    7
purpose:    Buy pc parts and then get your total for those items
Input:      Asks for the user inputs to get the items they want 
            and to navigate the user interface
output:     You total for shopping
PSA:        Not all parts may be real or have realistic prices
==================================================================
"""
import random
"""
===========
CONSTANTS
===========
"""
STORE_NAME = "PC-Picker"
TAX = .065
SHIPPING_COST = 5.99
FREE_SHIPPING_OVER = 1500.00
REQUIRED = ["Motherboard", "CPU", "RAM", "Storage", "Case"]

class Item:
    def __init__(self, name, price, category):
        self.name = name
        self.price = price
        self.category = category
        self.stock = random.randint(1,10)

ITEM = [
    Item("MSI B850M-A Pro", 169.99, "Motherboard"),
    Item("Gigabyte X870 Aorus Stealth AMD", 309.99, "Motherboard"),
    Item("Asus B850M-Plus TUF Gaming", 259.99, "Motherboard"),

    Item("Intel Core Ultra 9", 593.49, "CPU"),
    Item("AMD Ryzen 7", 479.00, "CPU"),
    Item("Intel Core Ultra 5", 167.49, "CPU"),

    Item("Corsair Vengeance LPX 32 GB DDR4", 242.99, "RAM"),
    Item("Corsair Vengeance LPX 32 GB DDR5", 369.99, "RAM"),
    Item("Corsair Vengeance 32GB DDR5", 349.99, "RAM"),

    Item("Samsung 990 Pro 2TB", 242.99, "Storage"),
    Item("Crucial P310 2TB", 259.99, "Storage"),
    Item("Samsung 990 Pro 2TB (Heatsink)", 399.99, "Storage"),

    Item("Gigabyte GeForce RTX 5050", 317.99, "GPU"),
    Item("PNY GeForce RTX 5080", 1289.99, "GPU"),
    Item("MSI Nvidia GeFroce RTX 5070", 679.99, "GPU"),

    Item("Air Cooling", 150.00,"Cooling System"),
    Item("Liquid Cooling", 200.00, "Cooling System"),
    Item("Custom Loop Cooling", 350.00,"Cooling System"),

    Item("Card Board Box", 0.00, "Case"),
    Item("NZXT H6 Flow ATX Mid Tower (Black)", 99.99, "Case"),
    Item("NZXT H9 Flow 2025 ATX Mid Tower (White)", 119.99, "Case"),  
]

CATEGORIES = ["Motherboard", "CPU", "RAM", "Storage", "GPU", "Cooling System", "Case"]

PRESETS = [
    {"Name": "Budget", "Items": [ITEM[0], ITEM[5], ITEM[6], ITEM[9], ITEM[12], ITEM[15], ITEM[18]]},
    {"Name": "Mid-Tier", "Items": [ITEM[2], ITEM[4], ITEM[8], ITEM[10], ITEM[14], ITEM[16], ITEM[19]]},
    {"Name": "Extreme", "Items":[ITEM[1], ITEM[3], ITEM[7], ITEM[11], ITEM[13], ITEM[17], ITEM[20]]},
]


def items_in(category):
    found = []
    for item in ITEM:
        if item.category == category:
            found.append(item)
    return found


def calculate_totals(cart):
    subtotal = 0
    for item in cart:
        subtotal = subtotal + item.price
    tax = subtotal * TAX
    if subtotal >= FREE_SHIPPING_OVER:
        shipping = 0
    else:
        shipping = SHIPPING_COST
    total = subtotal + tax + shipping
    return subtotal, total

def missing_required(cart):
    have = []
    for item in cart:
        have.append(item.category)
    missing = []
    for category in REQUIRED:
        if category not in have:
            missing.append(category)
    return missing


def show_cart(cart):
    if not cart:
        print("Your cart is empty.")
        return
    
    number = 1
    print("=" * 30 + " Cart " + "=" * 30)
    for item in cart:
        print(f"{number}: {item.name} - ${item.price:.2f}")
        number = number + 1
        subtotal, total = calculate_totals(cart)

    
    print("-" * 60)
    print(f"Subtotal: ${subtotal:.2f}")
    print(f"Total: ${total:.2f}")

def receipt(cart):
    print("=" * 30 + " RECEIPT " + "=" * 30)
    print("")

    subtotal = 0
    for item in cart:
        print(f"{item.name} - ${item.price:.2f} ")
        subtotal += item.price

    tax = TAX * subtotal

    
    if subtotal >= FREE_SHIPPING_OVER:
        shipping = 0
    else:
        shipping = SHIPPING_COST

    total = subtotal + tax + shipping
    print("-" * 60)
    print(f"Subtotal - ${subtotal:.2f} ")
    print(f"Tax - ${tax:.2f} ")
    print(f"Shipping - ${shipping:.2f}")
    print(f"Total - ${total:.2f}")
    print("=" * 60)

def main():
    cart = []

    while True:
        print("=" * 30 + f" {STORE_NAME} " + "=" * 30)
        number = 1

        for category in CATEGORIES:
            print(f"{number}: {category}")
            number = number + 1
        print("-" * 60)
        print("P: Preset Builds")
        print("V: View Cart")
        print("R: Remove one item")
        print("X: Clear whole cart")
        print("C: Checkout")
        print("Q: Leave, nothing was bought!")
        print("=" * 60)

        choice = input("Enter a choice:\n").strip().upper()
        print("")
        if choice.isdigit() and 1 <= int(choice) <= len(CATEGORIES):
            items = items_in(CATEGORIES[int(choice) - 1])

            number = 1
            for item in items:
                if item.stock == 0:
                    print(f"{number}: {item.name} - Out of stock😭")
                else:
                    print(f"{number}: {item.name} - ${item.price:.2f} {item.stock} left")
                number += 1
            print("-" * 60)
            selection = input("Choose one (Enter to leave to menu):\n ").lower().strip()
            if selection.isdigit() and 1 <= int(selection) <= len(items):
                item = items[int(selection) - 1]
                if item.stock == 0:
                    print("Sorry, this item is all sold out😭")
                else:
                    item.stock = item.stock - 1
                    cart.append(item)
                    print(f"Added {item.name}, to your cart")
            elif selection !="":
                print("Invalid choice")
                
        elif choice == "P":
            number = 1
            print("=" * 30 + " Presets " + "=" * 30)
            for preset in PRESETS:
                print(f"{number}: {preset['Name']}")
                number += 1

            selection = input("Select a preset:\n").lower().strip()
            if selection.isdigit() and 1 <= int(selection) <= len(PRESETS):
                preset = PRESETS[int(selection) - 1]
                if all(item.stock > 0 for item in preset["Items"]):
                    for item in preset["Items"]:
                        print(f"{item.name} - ${item.price:.2f}")
                        item.stock -= 1
                        cart.append(item)
                    
                else:   
                    print("This preset has an item out of stock.")
            else:
                print("Invalid option")
            
            
        elif choice == "V":
                if not cart:
                    print("Your cart is empty.")
                else:
                    show_cart(cart)
                
        elif choice == "R":
            if not cart:
                print("Your cart is empty.")
                continue

            number = 1
            print("=" * 30 + " One item removal " + "=" * 30)
            for item in cart:
                print(f"{number}: {item.name} - ${item.price:.2f}")
                number += 1
            print("-" * 60)
            remove_input = input("What item would you like to remove?\n").lower().strip()
            if remove_input.isdigit() and 1 <= int(remove_input) <= len(cart):
                removed_item = cart.pop(int(remove_input) - 1)
                removed_item.stock += 1
                print(f"{removed_item.name} was removed from your cart")
            else:
                print("Invalid choice")

        elif choice == "X":
            if not cart:
                print("Your cart is empty.")
                continue

            number = 1
            print("=" * 30 + " Cart removal " + "=" * 30)
            for item in cart:
                print(f"{number}: {item.name} - ${item.price:.2f}")
                number += 1
            print("-" * 60)
            print("Are you sure you want to clear your cart?")
            second_chance = input("yes / no:\n").lower().strip()
            print("-" * 60)
            if second_chance == "yes":
                for item in cart:
                    item.stock += 1
                cart.clear()
            elif second_chance == "no":
                print("Have fun with your shopping excursion!")

        elif choice =="C":
            if not cart:
                print("Your cart is empty.")
                continue

            missing = missing_required(cart)

            if missing:
                print(f"you are missing: {', '.join(missing)}")
                confirmation = input("Are you sure you want to proceed? (Yes / No)\n").lower().strip()
                if confirmation != "yes":
                    continue

            show_cart(cart)
            confirmation = input("Is the listed cart accurate? (Yes / No)\n").lower().strip()
            if confirmation == "yes":
                receipt(cart)
                print("Thank you for shopping, we value your purchase!🙂")
                break
                
                
                
                

        elif choice == "Q":
            if not cart:
                print("Thank you for stopping by. Come back soon!")
                break
            else:
                confirmation = input("There are items in your cart still, are you sure you want to leave (Yes / No)\n").lower().strip()
                if confirmation == "yes":
                    print("We appreciate your time, see you next time😔")
                    break
                else:
                    print("Enjoy your continued shopping experience")
                    continue
        else:
            print("Invalid option.")
            continue

if __name__ == "__main__":
    main()