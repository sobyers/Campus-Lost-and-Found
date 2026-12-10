# Campus Lost and Found Tracker – Test Log

## Project Overview
This test log records the testing completed for the Campus Lost and Found Tracker. The purpose is to make sure each feature works correctly and that the program handles different types of user input.

## Test Results

| Test # | Feature | Input / Steps | Expected Result | Actual Result | Status |
|---|---|---|---|---|---|
| 1 | Report Lost Item | Select option 1 and enter a water bottle with all required information. | Item is saved with a Lost status and assigned an ID. | Successful and ID created | Done |
| 2 | Report Found Item | Select option 2 and enter a set of keys with all required information. | Item is saved with a Found status and assigned an ID. | Successful and ID created | Done |
| 3 | Search by Name | Search for "Water Bottle." | The matching water bottle appears. | Same Item, Successful | Done |
| 4 | Search by Category | Search for "Electronics." | Items in the Electronics category appear. | Successful stated that the keys were there | Done |
| 5 | Search for Missing Item | Search for an item that has not been reported. | A message says no matching items were found. | Successfully stated 'No matching items were found.' | Done |
| 6 | View All Items | Select option 4 after reporting multiple items. | All reported items are displayed. | Successfully showed all reported items. | Done |
| 7 | Update Item Status | Select option 5 and change an item's status to Returned. | The item's status changes to Returned. | Successfully changed to 'Returned' | Done |
| 8 | Invalid Item ID | Enter an ID that does not exist. | A message says no item was found with that ID. | Successfully stated 'No item was found with that ID.' | Done |
| 9 | Invalid Menu Choice | Enter an invalid menu choice, such as 9. | An error message appears and the menu displays again. | Successfully stated 'Invalid choice. Please enter a number from 1 to 6.' | Done |
| 10 | Empty Item Name | Try reporting an item without entering a name. | The program asks the user to enter an item name. | Successfully stated 'Item name cannot be empty.' and asked to enter a new item. | Done |
| 11 | Empty Item List | Start with no reported items and select option 4. | A message says there are currently no reported items. | Succesfully stated 'There are currently no reported items.' | Done |
| 12 | Save and Load Data | Report an item, exit, reopen the program, and view all items. | Previously reported items are still available. | Successfully remembered the previous data after closing. | Done |
| 13 | Update Saved Data | Change an item's status, exit, reopen the program, and view the item. | The updated status is still saved. | Successfully updated the items status and saved changes after closing. | Done |
| 14 | Delete Saved Data | Delete an item, exit, reopen the program, and see if item has been removed. | The item has been removed from list and file. | Successfully removed item and saved changes to list after reopening. | Done |
| 15 | Date Formatting | Give a wrongly formatted or nonexistent date. | Date is prompted until correct format and existent date is given. | Successfully states what's wrong with the inputted date and prompts for a correct date. | Done |
| 16 | Outdated Deletion | Enter a new input six months older. | Items older than six months will be deleted. | Successfully deleted items that were six months older than the newest date logged by reported items. | Done |
| 17 | Sorts Items By Date | Enter an input older than a current input. | Entered input will be organized later than previous input | Successfully organized items from oldest to newest. | Done |
| 18 | Summarizes Categories | Enter an input then view all reported items. | End of 'View All Reported Items' has a summary of how many items are in each category. | Successfully outputs how many items are in each feature. | Done |

## Testing Summary

Testing will cover normal inputs, invalid inputs, empty data, and saving and loading information.

Any problems found during testing will be corrected before the final project submission.

## Known Limitations

- The current text-file format uses commas to separate item information. Commas inside item descriptions or other fields may cause loading problems.
- All required item fields must be entered before an item can be reported.
- Date function does not account for leap years.
- Delete outdated function only accounts for months not days. If the month is six months after it will get deleted even if the day makes it less than six months.
