# ==========================================
# INVENTORY MANAGEMENT SYSTEM
# ==========================================
inventory = {}
transaction_log = []
# ------------------------------------------
# Load inventory from file
# ------------------------------------------
def load_inventory():

    try:
        file = open("inventory.txt", "r")

        for line in file:

            data = line.strip().split(",")

            pid = data[0]

            inventory[pid] = {
                "name": data[1],
                "category": data[2],
                "price": float(data[3]),
                "quantity": int(data[4]),
                "reorder": int(data[5])
            }

        file.close()

        print("Inventory Loaded Successfully!")

    except FileNotFoundError:
        print("No Previous Inventory Found.")

# ------------------------------------------
# Save inventory to file
# ------------------------------------------
def save_inventory():

    file = open("inventory.txt", "w")

    for pid, product in inventory.items():

        file.write(
            f"{pid},{product['name']},{product['category']},"
            f"{product['price']},{product['quantity']},"
            f"{product['reorder']}\n"
        )

    file.close()

    print("Inventory Saved Successfully!")
# ------------------------------------------
# Add new product
# ------------------------------------------
def add_product():

    pid = input("Enter Product ID : ")

    if pid in inventory:
        print("Product ID Already Exists!")
        return

    name = input("Enter Product Name : ")
    category = input("Enter Category : ")

    price = float(input("Enter Price : "))
    quantity = int(input("Enter Quantity : "))
    reorder = int(input("Enter Reorder Level : "))

    inventory[pid] = {
        "name": name,
        "category": category,
        "price": price,
        "quantity": quantity,
        "reorder": reorder
    }

    print("Product Added Successfully!")

# ------------------------------------------
# Add stock
# ------------------------------------------
def stock_in():

    pid = input("Enter Product ID : ")

    if pid not in inventory:
        print("Product Not Found!")
        return

    qty = int(input("Enter Quantity To Add : "))

    inventory[pid]["quantity"] += qty

    transaction_log.append(
        f"IN - {pid} - {qty}"
    )

    print("Stock Updated Successfully!")

# ------------------------------------------
# Remove stock
# ------------------------------------------
def stock_out():

    pid = input("Enter Product ID : ")

    if pid not in inventory:
        print("Product Not Found!")
        return

    qty = int(input("Enter Quantity To Remove : "))

    if qty > inventory[pid]["quantity"]:
        print("Not Enough Stock!")
        return

    inventory[pid]["quantity"] -= qty

    transaction_log.append(
        f"OUT - {pid} - {qty}"
    )

    print("Stock Removed Successfully!")

# ------------------------------------------
# Display inventory
# ------------------------------------------
def view_inventory():

    if len(inventory) == 0:
        print("No Products Available")
        return

    print("\n========== INVENTORY ==========")

    for pid, product in inventory.items():

        value = (
            product["price"] *
            product["quantity"]
        )

        print("\nProduct ID :", pid)
        print("Name       :", product["name"])
        print("Category   :", product["category"])
        print("Price      :", product["price"])
        print("Quantity   :", product["quantity"])
        print("Value      :", value)

# ------------------------------------------
# Low stock products
# ------------------------------------------
def low_stock_alert():

    print("\n====== LOW STOCK ALERT ======")

    found = False

    for pid, product in inventory.items():

        if product["quantity"] <= product["reorder"]:

            print(
                pid,
                "-",
                product["name"]
            )

            found = True

    if not found:
        print("No Low Stock Items")

# ------------------------------------------
# Calculate total inventory value
# ------------------------------------------
def get_total_value():

    total = 0

    for product in inventory.values():

        total += (
            product["price"] *
            product["quantity"]
        )

    return total

# ------------------------------------------
# Generate inventory report
# ------------------------------------------
def generate_report():

    categories = set()

    highest_value = 0
    highest_product = ""

    for product in inventory.values():

        categories.add(
            product["category"]
        )

        value = (
            product["price"] *
            product["quantity"]
        )

        if value > highest_value:

            highest_value = value
            highest_product = product["name"]

    print("\n====== INVENTORY REPORT ======")

    print(
        "Total Products :",
        len(inventory)
    )

    print(
        "Total Stock Value : Rs.",
        get_total_value()
    )

    print(
        "Categories :",
        ", ".join(categories)
    )

    print(
        "Highest Value Product :",
        highest_product
    )

# ------------------------------------------
# View transaction history
# ------------------------------------------
def view_transactions():

    print("\n====== TRANSACTION LOG ======")

    if len(transaction_log) == 0:
        print("No Transactions Yet")
        return

    for item in transaction_log:
        print(item)

# ------------------------------------------
# Main Menu
# ------------------------------------------
def menu():

    while True:

        print("\n")
        print("=" * 40)
        print(" INVENTORY MANAGEMENT SYSTEM ")
        print("=" * 40)

        print("1. Add Product")
        print("2. Stock In")
        print("3. Stock Out")
        print("4. View Inventory")
        print("5. Low Stock Alert")
        print("6. Generate Report")
        print("7. Transaction Log")
        print("8. Save & Exit")

        choice = input("Enter Choice : ")

        if choice == "1":
            add_product()

        elif choice == "2":
            stock_in()

        elif choice == "3":
            stock_out()

        elif choice == "4":
            view_inventory()

        elif choice == "5":
            low_stock_alert()

        elif choice == "6":
            generate_report()

        elif choice == "7":
            view_transactions()

        elif choice == "8":

            save_inventory()

            print("Thank You!")

            break

        else:
            print("Invalid Choice!")

# ------------------------------------------
# Program Starts Here
# ------------------------------------------
load_inventory()
menu()