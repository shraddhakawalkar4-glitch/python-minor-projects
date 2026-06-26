from datetime import datetime, timedelta

# Store all books in a dictionary
books = {}

# Add a new book to the library
def add_book():

    isbn = input("Enter ISBN Number : ").strip()

    # Prevent duplicate ISBN entries
    if isbn in books:
        print("\nBook already exists!\n")
        return

    title = input("Enter Book Title : ")
    author = input("Enter Author Name : ")

    # Store book details in nested dictionary
    books[isbn] = {
        "title": title,
        "author": author,
        "available": True,
        "borrower": "",
        "student_id": "",
        "issue_date": None
    }

    print("\nBook Added Successfully!\n")

# Issue a book to a student
def issue_book():

    isbn = input("Enter ISBN Number : ").strip()

    # Check whether book exists
    if isbn not in books:
        print("\nBook Not Found!\n")
        return

    # Check whether book is already issued
    if not books[isbn]["available"]:
        print("\nBook Already Issued!\n")
        return

    student_id = input("Enter Student ID : ")
    borrower = input("Enter Borrower Name : ")

    # Store current date and due date
    issue_date = datetime.now()
    due_date = issue_date + timedelta(days=7)

    # Update book status
    books[isbn]["available"] = False
    books[isbn]["student_id"] = student_id
    books[isbn]["borrower"] = borrower
    books[isbn]["issue_date"] = issue_date

    print("\n===================================")
    print("      BOOK ISSUED SUCCESSFULLY")
    print("===================================")
    print("Title      :", books[isbn]["title"])
    print("Borrower   :", borrower)
    print("Due Date   :", due_date.strftime("%d-%m-%Y"))
    print("===================================")

# Return an issued book
def return_book():

    isbn = input("Enter ISBN Number : ").strip()

    # Check whether book exists
    if isbn not in books:
        print("\nBook Not Found!\n")
        return

    # Check whether book is already available
    if books[isbn]["available"]:
        print("\nBook Already Available!\n")
        return

    issue_date = books[isbn]["issue_date"]

    # Calculate number of days book was kept
    days_used = (datetime.now() - issue_date).days

    fine = 0

    # Fine = Rs.2 per day after 7 days
    if days_used > 7:
        fine = (days_used - 7) * 2

    # Reset book details
    books[isbn]["available"] = True
    books[isbn]["borrower"] = ""
    books[isbn]["student_id"] = ""
    books[isbn]["issue_date"] = None

    print("\n===================================")
    print("      BOOK RETURNED SUCCESSFULLY")
    print("===================================")

    if fine > 0:
        print("Fine Amount : Rs.", fine)
    else:
        print("No Fine")

    print("===================================")

# Search book using ISBN, title or author
def search_book():

    keyword = input(
        "Enter ISBN, Title or Author : "
    ).lower()

    found = False

    # Search through all books
    for isbn, data in books.items():

        if (keyword in isbn.lower() or
                keyword in data["title"].lower() or
                keyword in data["author"].lower()):

            print("\n-----------------------------------")
            print("ISBN      :", isbn)
            print("Title     :", data["title"])
            print("Author    :", data["author"])

            if data["available"]:
                print("Status    : Available")
            else:
                print("Status    : Issued")

            print("-----------------------------------")

            found = True

    if not found:
        print("\nNo Matching Book Found.\n")

# Display complete catalog
def view_catalog():

    if not books:
        print("\nLibrary is Empty.\n")
        return

    print("\n")
    print("=" * 65)
    print("               LIBRARY CATALOG")
    print("=" * 65)

    # Display every book
    for isbn, data in books.items():

        status = "Available"

        if not data["available"]:
            status = "Issued"

        print("-" * 65)
        print("ISBN      :", isbn)
        print("Title     :", data["title"])
        print("Author    :", data["author"])
        print("Status    :", status)

        if not data["available"]:
            print("Borrower  :", data["borrower"])

        print("-" * 65)

# Show library statistics
def count_books():

    available = 0
    issued = 0

    # Count available and issued books
    for data in books.values():

        if data["available"]:
            available += 1
        else:
            issued += 1

    print("\n===================================")
    print("         LIBRARY SUMMARY")
    print("===================================")
    print("Total Books     :", len(books))
    print("Available Books :", available)
    print("Issued Books    :", issued)
    print("===================================")

# Export catalog into text file
def export_catalog():

    with open("library_catalog.txt", "w") as file:

        file.write("LIBRARY CATALOG\n")
        file.write("=" * 50 + "\n")

        # Write each book record into file
        for isbn, data in books.items():

            status = "Available"

            if not data["available"]:
                status = "Issued"

            file.write(f"ISBN : {isbn}\n")
            file.write(f"Title : {data['title']}\n")
            file.write(f"Author : {data['author']}\n")
            file.write(f"Status : {status}\n")
            file.write("-" * 50 + "\n")

    print("\nCatalog Exported Successfully!\n")

# Display menu options
def show_menu():

    print("\n")
    print("=" * 50)
    print("      ---LIBRARY MANAGEMENT SYSTEM---")
    print("=" * 50)

    print("1. Add Book")
    print("2. Issue Book")
    print("3. Return Book")
    print("4. Search Book")
    print("5. View Catalog")
    print("6. Library Summary")
    print("7. Export Catalog")
    print("8. Exit")

    print("=" * 50)

# Main program starts here
while True:

    show_menu()

    try:

        choice = int(input("Enter Choice : "))

        if choice == 1:
            add_book()

        elif choice == 2:
            issue_book()

        elif choice == 3:
            return_book()

        elif choice == 4:
            search_book()

        elif choice == 5:
            view_catalog()

        elif choice == 6:
            count_books()

        elif choice == 7:
            export_catalog()

        elif choice == 8:
            print("\nThank You For Using Library Management System!")
            break

        else:
            print("\nPlease Enter Valid Choice.\n")

    # Handle invalid input
    except ValueError:
        print("\nNumbers Only Allowed!\n")