# ==========================================
# PERSONAL EXPENSE TRACKER
# ==========================================
# List to store all expenses
expenses = []

# Take monthly budget from user
budget = float(input("Enter Monthly Budget (Rs.) : "))

# ------------------------------------------
# Add a new expense
# ------------------------------------------
def add_expense():

    description = input("Enter Description : ")
    category = input("Enter Category : ")

    try:
        amount = float(input("Enter Amount : "))

        if amount <= 0:
            print("Amount must be greater than 0")
            return

    except ValueError:
        print("Invalid Amount")
        return

    date = input("Enter Date (DD-MM-YYYY) : ")

    # Store expense details in dictionary
    expense = {
        "description": description,
        "category": category,
        "amount": amount,
        "date": date
    }

    expenses.append(expense)

    # Calculate running total
    total = 0

    for item in expenses:
        total += item["amount"]

    print("\nExpense Added Successfully!")
    print("Current Spending : Rs.", total)

# ------------------------------------------
# Display all expenses
# ------------------------------------------
def view_expenses():

    if not expenses:
        print("No Expenses Found.")
        return

    print("\n" + "=" * 75)
    print("                     EXPENSE LIST")
    print("=" * 75)

    print("No  Description      Category      Amount      Date")
    print("-" * 75)

    count = 1

    for expense in expenses:

        print(
            count,
            " ",
            expense["description"],
            " " * (15 - len(expense["description"])),
            expense["category"],
            " " * (12 - len(expense["category"])),
            expense["amount"],
            " " * 5,
            expense["date"]
        )

        count += 1

# ------------------------------------------
# Category-wise expense summary
# ------------------------------------------
def category_summary():

    if not expenses:
        print("No Expenses Found.")
        return

    summary = {}

    for expense in expenses:

        category = expense["category"]

        if category in summary:
            summary[category] += expense["amount"]
        else:
            summary[category] = expense["amount"]

    print("\n====== CATEGORY SUMMARY ======")

    for category, amount in summary.items():
        print(category, ": Rs.", amount)

# ------------------------------------------
# Find highest spending category
# ------------------------------------------
def get_top_category():

    if not expenses:
        return

    summary = {}

    for expense in expenses:

        category = expense["category"]

        if category in summary:
            summary[category] += expense["amount"]
        else:
            summary[category] = expense["amount"]

    top = max(summary, key=summary.get)

    print("\n====== TOP CATEGORY ======")
    print("Category :", top)
    print("Amount   : Rs.", summary[top])

# ------------------------------------------
# Budget Report
# ------------------------------------------
def budget_report():

    total_spent = 0

    for expense in expenses:
        total_spent += expense["amount"]

    remaining = budget - total_spent

    percent = (total_spent / budget) * 100

    print("\n" + "=" * 40)
    print("         BUDGET REPORT")
    print("=" * 40)

    print("Budget Limit :", budget)
    print("Total Spent  :", total_spent)
    print("Remaining    :", remaining)
    print("Used         :", round(percent, 2), "%")

    if percent >= 100:
        print("ALERT : Budget Exceeded!")

    elif percent >= 80:
        print("WARNING : More than 80% Budget Used")

    else:
        print("Budget Under Control")

    # Show top category
    summary = {}

    for expense in expenses:

        category = expense["category"]

        if category in summary:
            summary[category] += expense["amount"]
        else:
            summary[category] = expense["amount"]

    if summary:

        top = max(summary, key=summary.get)

        print("Top Category :", top)
        print("Amount       : Rs.", summary[top])

# ------------------------------------------
# Filter expenses by category
# ------------------------------------------
def filter_by_category():

    category = input("Enter Category : ").lower()

    found = False

    print("\n====== FILTERED EXPENSES ======")

    for expense in expenses:

        if expense["category"].lower() == category:

            print("Description :", expense["description"])
            print("Amount      : Rs.", expense["amount"])
            print("Date        :", expense["date"])
            print("-" * 30)

            found = True

    if not found:
        print("No Expenses Found")

# ------------------------------------------
# Find most expensive expense
# ------------------------------------------
def highest_expense():

    if not expenses:
        print("No Expenses Found")
        return

    highest = expenses[0]

    for expense in expenses:

        if expense["amount"] > highest["amount"]:
            highest = expense

    print("\n====== MOST EXPENSIVE EXPENSE ======")

    print("Description :", highest["description"])
    print("Category    :", highest["category"])
    print("Amount      : Rs.", highest["amount"])
    print("Date        :", highest["date"])

# ------------------------------------------
# Calculate average daily spending
# ------------------------------------------
def average_daily_spending():

    if not expenses:
        print("No Expenses Found")
        return

    total = 0
    dates = set()

    for expense in expenses:

        total += expense["amount"]
        dates.add(expense["date"])

    average = total / len(dates)

    print("\n====== AVERAGE DAILY SPENDING ======")
    print("Average Spending : Rs.", round(average, 2))

# ------------------------------------------
# Save expense log into text file
# ------------------------------------------
def save_to_file():

    file = open("expenses.txt", "w")

    for expense in expenses:

        file.write(
            expense["description"] + " | " +
            expense["category"] + " | " +
            str(expense["amount"]) + " | " +
            expense["date"] + "\n"
        )

    file.close()

    print("Expenses Saved Successfully!")

# ------------------------------------------
# Display menu
# ------------------------------------------
def show_menu():

    print("\n")
    print("=" * 50)
    print("        PERSONAL EXPENSE TRACKER")
    print("=" * 50)
    print("Monthly Budget : Rs.", budget)
    print("=" * 50)

    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Category Summary")
    print("4. Budget Report")
    print("5. Top Category")
    print("6. Filter By Category")
    print("7. Most Expensive Expense")
    print("8. Average Daily Spending")
    print("9. Save & Exit")

    print("=" * 50)

# ------------------------------------------
# Main Program
# ------------------------------------------
while True:

    show_menu()

    try:

        choice = int(input("Enter Choice : "))

        if choice == 1:
            add_expense()

        elif choice == 2:
            view_expenses()

        elif choice == 3:
            category_summary()

        elif choice == 4:
            budget_report()

        elif choice == 5:
            get_top_category()

        elif choice == 6:
            filter_by_category()

        elif choice == 7:
            highest_expense()

        elif choice == 8:
            average_daily_spending()

        elif choice == 9:

            save_to_file()

            print("\nThank You For Using Personal Expense Tracker!")
            break

        else:
            print("Invalid Choice")

    except ValueError:
        print("Please Enter Numbers Only")