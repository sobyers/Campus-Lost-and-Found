# Campus Lost and Found Tracker
# This program allows users to report, search, and manage lost and found items.

import json

# List to store all reported items
items = []

# Keeps track of the next item ID
next_id = 1


# Displays the main menu
def main_menu():

    print("\n==============================")
    print("     CAMPUS LOST AND FOUND")
    print("==============================")
    print("1. Report a Lost Item")
    print("2. Report a Found Item")
    print("3. Search for an Item")
    print("4. View All Reported Items")
    print("5. Update an Item's Status")
    print("6. Exit")
    print("==============================")


# Reports a lost or found item
def report_item(status):

    global next_id

    print("\nEnter the following item information:")

    name = input("Item name: ")
    description = input("Description: ")
    category = input("Category: ")
    location = input("Location lost or found: ")
    date = input("Date lost or found: ")

    item = {
        "id": next_id,
        "name": name,
        "description": description,
        "category": category,
        "location": location,
        "date": date,
        "status": status
    }

    items.append(item)

    print("\nItem successfully reported!")
    print("Your item ID is:", next_id)

    next_id = next_id + 1


# Runs the program
def main():

    choice = 0

    while choice != 6:

        main_menu()

        choice = int(input("Enter your choice: "))

        if choice == 1:
            report_item("Lost")

        elif choice == 2:
            report_item("Found")

        elif choice == 3:
            print("Search for an Item")

        elif choice == 4:
            print("View All Reported Items")

        elif choice == 5:
            print("Update an Item's Status")

        elif choice == 6:
            print("Thank you for using Campus Lost and Found!")

        else:
            print("Invalid choice. Please try again.")


# Starts the program
main()
