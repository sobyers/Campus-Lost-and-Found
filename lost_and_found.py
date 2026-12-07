# Campus Lost and Found Tracker
# This program allows users to report, search, and manage lost and found items.

# List to store all reported items
items = []

# Keeps track of the next item ID
next_id = 1


# Loads saved items from the file
def load_items():

    global items, next_id

    try:
        file = open("items.txt", "r")

        for line in file:
            information = line.split(",")

            item = {
                "id": int(information[0]),
                "name": information[1],
                "description": information[2],
                "category": information[3],
                "location": information[4],
                "date": information[5],
                "status": information[6].strip()
            }

            items.append(item)

            if item["id"] >= next_id:
                next_id = item["id"] + 1

        file.close()

    except FileNotFoundError:
        items = []


# Saves items to the file
def save_items():

    file = open("items.txt", "w")

    for item in items:

        file.write(str(item["id"]) + ",")
        file.write(item["name"] + ",")
        file.write(item["description"] + ",")
        file.write(item["category"] + ",")
        file.write(item["location"] + ",")
        file.write(item["date"] + ",")
        file.write(item["status"] + "\n")

    file.close()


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


# Displays information about an item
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

    name = input("Item name: ")

    while name == "":
        print("Item name cannot be empty.")
        name = input("Item name: ")

    description = input("Description: ")

    while description == "":
        print("Description cannot be empty.")
        description = input("Description: ")

    category = input("Category: ")

    while category == "":
        print("Category cannot be empty.")
        category = input("Category: ")

    location = input("Location lost or found: ")

    while location == "":
        print("Location cannot be empty.")
        location = input("Location lost or found: ")

    date = input("Date lost or found: ")

    while date == "":
        print("Date cannot be empty.")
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

    save_items()

    print("\nItem successfully reported!")
    print("Your item ID is:", next_id)

    next_id = next_id + 1


# Searches for an item by name, category, or location
def search_items():

    search = input("\nEnter an item name, category, or location: ")

    found = False

    if search == "":
        print("Please enter something to search for.")

    else:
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
        item_id = input("\nEnter the ID of the item you want to update: ")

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

                elif new_status == "2":
                    item["status"] = "Found"

                elif new_status == "3":
                    item["status"] = "Returned"

                else:
                    print("\nInvalid status choice.")

                if new_status == "1" or new_status == "2" or new_status == "3":
                    save_items()
                    print("\nStatus successfully updated.")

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
