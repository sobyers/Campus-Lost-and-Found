# Campus Lost and Found Tracker
### Approved Project Proposal

## Group Information

- **Group Number:** Team 7
- **Project Title:** Campus Lost and Found Tracker
- **Group Members:**
  - Kallie Keiter
  - Sophia Byers
- **GitHub Usernames:**
  - kkeiter
  - sobyers

---

## 1. Problem and Users

Our project is a Lost and Found Tracker designed to help college students keep track of lost belongings. Students often lose things like water bottles, keys, wallets, headphones, and backpacks, and finding them can be difficult without an organized system.

Our application will allow students to report lost or found items and search through existing reports. This will make it easier for students and campus staff to help return lost belongings.

## 2. Application Workflow

When the program starts, users will see a main menu with these options:

1. Report a Lost Item
2. Report a Found Item
3. Search for an Item
4. View All Reported Items
5. Update an Item's Status
6. Exit

Users will enter information such as the item's name, description, category, and location. The program will save the information, display search results, and allow users to update item statuses.

The menu will continue until the user chooses to exit. All reports will be saved to a file so they are available the next time the program is opened.

## 3. Core Features

### Feature 1: Report Lost and Found Items

Users can report lost or found items by entering information such as the name, description, category, and location. Each item will receive a unique ID.

### Feature 2: Search for Items

Users can search for items by name, category, or location. The program will display any matching results.

### Feature 3: View and Update Reports

Users can view all reported items and see whether they are lost, found, or returned. They can also update an item's status when it has been returned.

### Optional Extensions

- Delete incorrect or outdated reports.
- Sort items by date or category.
- Display a summary of reported items.

## 4. Originality Statement

Our project is different from previous homework and labs because it focuses on solving a real-world problem. Instead of completing calculations, playing a game, or recommending movies, our application will help students report, search for, and manage lost belongings.

Although we will use similar Python concepts, the purpose and features of our application are different.

## 5. Course Concept Plan

Our project will use the following Python concepts:

- **Conditionals:** Check menu choices and validate information.
- **Loops:** Keep the menu running and search through reported items.
- **Functions:** Separate the different features into individual functions.
- **Lists:** Store multiple reported items.
- **Dictionaries:** Store each item's information, including its ID, name, description, category, location, date, and status.
- **File Handling:** Use a JSON file to save and load reports.
- **Classes and Objects:** We do not plan to use these because lists and dictionaries should be enough for our project.

## 6. Data and Validation

We will store each item's ID, name, description, category, location, date reported, and current status. The information will be stored in a list of dictionaries and saved in a JSON file.

We will check for invalid menu choices, empty required fields, and incorrect item IDs. If the saved file does not exist when the program starts, it will create an empty list and allow the user to continue.

## 7. Team Plan

### Member 1: Kallie Keiter

- Work on reporting lost and found items.
- Develop the search feature.

### Member 2: Sophia Byers

- Work on displaying reported items.
- Develop the status update feature.
- Work on the main menu and file handling.

### Shared Responsibilities

We will work together to combine our code, test the different features, and fix any errors. We will use GitHub to share our work and keep track of our progress.

## 8. GitHub Repository and Project Milestones

We plan to create a shared GitHub repository where both members can work on the project and keep track of changes. We will use it to share code, review each other's work, and stay organized.

Our project milestones include:

1. Get our project proposal approved. 12/2
2. Start building our assigned features. 12/2
3. Combine our code into one working program. 12/6
4. Test the application and fix any problems. 12/7
5. Finish the README and testing log. 12/8
6. Record our final project presentation. 12/9

## 9. Initial Testing Plan

We will test our program using valid data, invalid inputs, and edge cases to confirm everything operates correctly.

We plan to verify standard entries, bad input choices, and empty-state conditions to ensure all options produce the expected results.

## 10. Corrections
We added our user names.
We added real test cases like searching for an item that doesn't exist, an empty item name, or an invalid ID. There's also a save, close, and restart test.
We added dates to our milestones. 
