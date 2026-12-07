# Campus Lost and Found Tracker
# This program allows users to report, search, and manage lost and found items.

import json

# List to store all reported items
items = []

# Keeps track of the next item ID
next_id = 1


# Loads saved items from the JSON file
def load_items():

    global items, next_id

    try:
        with open("items.json", "r") as file:
            loaded_items = json.load(file)

        if type(loaded_items) == list:
            items = loaded_items

            # Finds the next available ID
            for item in items:
                if item["id"] >= next_id:
                    next_id = item["id"] + 1

        else:
            print("The saved data is not in the correct format.")
            items = []

    except FileNotFoundError:
        items = []

    except json.JSONDecodeError:
        print("The saved data could not be read.")
        items = []


# Saves items to the JSON file
def save_items():

    try:
        with open("items.json", "w") as file:
            json.dump(items, file, indent=4)

    except OSError:
        print("There was a problem saving the items.")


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


# Displays information about one item
def display_item(item):

    print("\n------------------------------")
    print("Item ID:", item["id"])
    print("Name:", item["name"])
    print("Description:", item["description"])
    print("Category:", item["category"])
    print("Location:", item["location"])
    print("Date:", item["date"])
    print("Status:", item["status"])


# Reports a lost or found item
def report_item(status):

    global next_id

    print("\nEnter the following item information:")

    name = input("Item name: ").strip()

    while name == "":
        print("Item name cannot be empty.")
        name = input("Item name: ").strip()

    description = input("Description: ").strip()

    while description == "":
        print("Description cannot be empty.")
        description = input("Description: ").strip()

    category = input("Category: ").strip()

    while category == "":
        print("Category cannot be empty.")
        category = input("Category: ").strip()

    location = input("Location lost or found: ").strip()

    while location == "":
        print("Location cannot be empty.")
        location = input("Location lost or found: ").strip()

    date = input("Date lost or found: ").strip()

    while date == "":
        print("Date cannot be empty.")
        date = input("Date lost or found: ").strip()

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

    save_items()

    print("\nItem successfully reported!")
    print("Your item ID is:", next_id)

    next_id = next_id + 1


# Searches for an item by name, category, or location
def search_items():

    search = input("\nEnter an item name, category, or location: ").strip()

    if search == "":
        print("Please enter something to search for.")

    else:
        found = False

        for item in items:

            if (search.lower() in item["name"].lower()
                    or search.lower() in item["category"].lower()
                    or search.lower() in item["location"].lower()):

                display_item(item)
                found = True

        if found == False:
            print("\nNo matching items were found.")


# Displays all reported items
def view_all_items():

    if len(items) == 0:
        print("\nThere are currently no reported items.")

    else:
        print("\n========== ALL REPORTED ITEMS ==========")

        for item in items:
            display_item(item)

        print("\n========================================")


# Updates the status of an item
def update_item_status():

    if len(items) == 0:
        print("\nThere are no items to update.")

    else:
        print("\n========== UPDATE ITEM STATUS ==========")

        item_id = input("Enter the ID of the item you want to update: ")

        found = False

        for item in items:

            if str(item["id"]) == item_id:

                print("\nItem found:", item["name"])
                print("Current status:", item["status"])

                print("\nChoose the new status:")
                print("1. Lost")
                print("2. Found")
                print("3. Returned")

                new_status = input("Enter your choice: ")

                if new_status == "1":
                    item["status"] = "Lost"
                    print("\nStatus updated to Lost.")
                    save_items()

                elif new_status == "2":
                    item["status"] = "Found"
                    print("\nStatus updated to Found.")
                    save_items()

                elif new_status == "3":
                    item["status"] = "Returned"
                    print("\nStatus updated to Returned.")
                    save_items()

                else:
                    print("\nInvalid status choice.")

                found = True

        if found == False:
            print("\nNo item was found with that ID.")


# Runs the program
def main():

    load_items()

    choice = ""

    while choice != "6":

        main_menu()

        choice = input("Enter your choice: ")

        if choice == "1":
            report_item("Lost")

        elif choice == "2":
            report_item("Found")

        elif choice == "3":
            search_items()

        elif choice == "4":
            view_all_items()

        elif choice == "5":
            update_item_status()

        elif choice == "6":
            print("\nThank you for using Campus Lost and Found!")

        else:
            print("\nInvalid choice. Please enter a number from 1 to 6.")


# Starts the program
main()
