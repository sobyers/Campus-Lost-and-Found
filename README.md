# Campus-Lost-and-Found
Group 7: Campus Lost and Found project for CIS 116.

## Team Members
Kallie Keiter and Sophia Byers

## Python Version
Python Version 3.14.2

## Purpose
Online we've seen a lot of posts about people around campus losing objects and struggling to try and find them. The purpose of this project is to create an application that allows users to report and find lost items, storing all reported items within a file giving each item a unique ID. Users can search for specific items in the list as well as view all items regardless of whether they are marked lost or found. Having an easy-to-use logging system of items found around campus will help to solve the lost and found issue.

## Features
- Users can report an item that they have found, giving the item a name, description, category, and the location and date the item was found.
- Users can report an item that they have lost, giving the item a name, description, category, and the location and date the item was lost.
- Specific lost items can be searched for in the file using name, location, or category. If the search matches any of these categories the user will receive a matching item or will be informed there are no items matching that description.
- Users can see every item listed in the file with their ID, name, description, category, location, date added, and whether the item is lost, found, or returned from items with the oldest date to items with the newest date.
- Users can update an items status (lost, found, or returned).
- Users can delete items from the file.
- Items with a date six months older than the item with the newest date are automatically deleted.

The program uses fourteen functions: five for the menu options, a main function, a function that displays the main menu, a function that displays the listed information about each item, a function that loads entries from the text file, a function that saves items to the text file, a function that ensures that the date is formatted correctly and exists, a function that bubble sorts the list by newest date, a function that summarizes all categories of data, and a function that deletes outdated data.

## Exact Run Command
python Campus-Lost-and-Found.py

## Usage Instructions
- Select a number from the displayed menu, both valid and invalid will show a result.
- Fill in all fields the program prompts.
- Select an integer 1-7 for a category.
- Format date as mm/dd/yyyy.

## File Descriptions
- Approved Proposal: Submitted proposal approved by the professor.
- Contribution Summary: Summarizes what work each team member did in the coding, testing, documenting, and reviewing stages.
- item.json: File used to store all reported items.
- lost_and_found.py: Holds all of the python code for the program. All information is stored in a json file.
- test_log.md: Record of our program execution using persistence tests, edge cases, valid and invalid inputs, and all fixes made during trial runs.

## Known Limitations
- The current text-file format uses commas to separate item information. Commas inside item descriptions or other fields may cause loading problems.
- All required item fields must be entered before an item can be reported.
- Date function does not account for leap years.
- Delete outdated function only accounts for months not days. If the month is six months after it will get deleted even if the day makes it less than six months
