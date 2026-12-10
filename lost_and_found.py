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
        file = open("items.json", "r")

        data = file.read()
        file.close()

        items = json.loads(data)

        for item in items:
            if item["id"] >= next_id:
                next_id = item["id"] + 1

    except FileNotFoundError:
        items = []


# Saves items to the JSON file
def save_items():

    file = open("items.json", "w")

    data = json.dumps(items, indent=4)

    file.write(data)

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
    print("6. Delete a Reported Item")
    print("7. Exit")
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


# Check if date given follows format
def valid_date(date):
    
    if len(date) != 10 or date[2] != "/" or date[5] != "/":
        print("Incorrect Format.")
        return False

    segments = date.split("/")
    month = segments[0]
    day = segments[1]
    year = segments[2]

    if not(month.isdigit() and day.isdigit() and year.isdigit()):
        print("Incorrect Format.")
        return False

    month = int(month)
    day = int(day)
    year = int(year)

    if month < 1 or month > 12:
        print("Month does not exist.")
        return False
    
    if day < 1:
        print("Day does not exist.")
        return False
    
    else:
        
        if month == 3 or month == 5 or month == 7 or month == 8 or month == 12:
        
            if day > 31:
                print("Day does not exist.")
                return False
        
        elif month == 1 or month == 4 or month == 6 or month == 9 or month == 10 or month == 11:
        
            if day > 30:
                print("Day does not exist.")
                return False
        
        elif month == 2:
        
            if day > 28:
                print("Day does not exist.")
                return False
       
    return True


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

    print("Please select a category:\n1. Cell Phones\n2. Keys\n3. Wallets\n4. Water Bottles\n5. Clothes\n6. Sports Equipment\n7. Miscellaneous")
    category = input("Category: ")
    
    while not(category.isdigit()) or int(category) < 1 or int(category) > 7:
        if category == "":
            print("Category cannot be empty.")
        
        else:
            print("Category must be a number between 1 and 7.")

        category = input("Category: ")

    category = int(category)
    
    if category == 1:
        category = "Cell Phones"
    
    elif category == 2:
        category = "Keys"
    
    elif category == 3:
        category = "Wallets"
    
    elif category == 4:
        category = "Water Bottles"
    
    elif category == 5:
        category = "Clothes"
    
    elif category == 6:
        category = "Sports Equipment"
    
    elif category == 7:
        category = "Miscellaneous"

    location = input("Location lost or found: ")

    while location == "":
        print("Location cannot be empty.")
        location = input("Location lost or found: ")

    stop_loop = False
    
    while stop_loop == False:
        print("Please format date as mm/dd/yyyy")
        date = input("Date lost or found: ")
        if valid_date(date):
            stop_loop = True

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


# Gives a number for how many items are in each category
def summarize_categories():
    
    categories = {}
    
    for item in items:
        
        if item["category"] not in categories:
            categories[item["category"]] = 1
        
        else:
            categories[item["category"]] += 1
    
    for key, value in categories.items():
        print(f"\n{key}: {value}")
        print("\n========================================")


# Deletes entries from the text file
def delete_reported():  
    
    delete_ID = input("Enter the ID of the item you you want to delete. ").strip()
    
    for item in items:
        
        if str(item["id"]) == delete_ID:
            items.remove(item)
            save_items()
            print("Item Deleted.")
            return
    
    print("Item not found.")


# Deletes items that are six months older than the newest item by month and year
def delete_outdated():
    
    newest_year = 0
    newest_month = 0
    
    for item in items:
        split_date = item["date"].split("/")
        month = int(split_date[0])
        year = int(split_date[2])
        
        if year > newest_year:
            newest_year = year
            newest_month = month
        elif year == newest_year and month > newest_month:
            newest_month = month

    newest_item = newest_year * 12 + newest_month
    outdated_items = []

    for item in items:
        split_date = item["date"].split("/")
        month = int(split_date[0])
        year = int(split_date[2])

        item_date = year * 12 + month

        if newest_item - item_date > 6:
            outdated_items.append(item)

    for item in outdated_items:
        items.remove(item)

# Sorts all items from newest to oldest by date lost/found
def sort_by():
    
    count = len(items)
    
    for m in range(count):
    
        for n in range(count - m - 1):
            split_date1 = items[n]["date"].split("/")
            month1 = int(split_date1[0])
            day1 = int(split_date1[1])
            year1 = int(split_date1[2])

            split_date2 = items[n+1]["date"].split("/")
            month2 = int(split_date2[0])
            day2 = int(split_date2[1])
            year2 = int(split_date2[2])

            swap = False

            if year1 > year2:
                swap = True
            
            elif year1 == year2 and month1 > month2:
                swap = True
            
            elif year1 == year2 and month1 == month2 and day1 > day2:
                swap = True

            if swap:
                temp = items[n]
                items[n] = items[n+1]
                items[n+1] = temp


# Runs the program
def main():

    load_items()

    choice = ""

    while choice != "8":

        main_menu()
        delete_outdated()
        sort_by()

        choice = input("Enter your choice: ")

        if choice == "1":
            report_item("Lost")

        elif choice == "2":
            report_item("Found")

        elif choice == "3":
            search_items()

        elif choice == "4":
            view_all_items()
            summarize_categories()

        elif choice == "5":
            update_item_status()

        elif choice == "6":
            delete_reported()
        
        elif choice == "7":
            print("\nThank you for using Campus Lost and Found!")
            choice = "8"

        else:
            print("\nInvalid choice. Please enter a number from 1 to 6.")


# Starts the program
main()
