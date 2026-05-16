# Project Overview
 This Python Application manages and organizes my daily class schedule. I prefer my schedule to be structured, easy to read, and always updated to keep track of my academic routine effectively. This CLI based application follows a modular design and Object Oriented Programming (OOP) principles with clean separation of data, logic and user interface.
 Users can easily create unlimited schedule timetables, add subjects with room numbers, time slots, instructors, and notes for reminders or special instructions. You can also search subjects by name or instructor, sort the schedule by time or subject, and save all the data automatically to the json file.

 # KEY FEATURES OF THE CLI-based Class Schedule Manager
 * Create & delete multiple schedules / semesters
 * Add subjects + details: time, room, instructor, notes
 * Remove or edit existing subjects
 * View full schedule in organized format
 * Search subjects by name, instructor, or room
 * Sort schedule by: Time | Subject Name | Instructor
 * View total weekly hours or daily load
 * Search across all schedules at once
 * Delete all schedules / reset data
 * Data persistence: Auto-save / auto-load from JSON
 * Full error handling (never crashes on invalid input)

 # Error Handling
 Built-in protection ensures the app never crashes:
 - Empty input → Clear message
 - Duplicate entries → Blocked
 - Invalid menu choices → Guided correction
 - Corrupted/missing JSON → Auto-reset safely
 - Wrong data type → Rejected with instruction

 # Advanced Python Concepts Used
 1. List Comprehension - Filter/search data in one line ( models.py Line 99, main.py Line 272)
 2. Context Manager - Safe file handling ( main.py Line 53, 80)
 3. @classmethod - Create objects from saved JSON ( models.py Line 139)
 4. Magic/Dunder Methods - _str_ , _eq_ , _hash_ for clean object behavior
 5. Type Hints - Clear data types for readability & error prevention
 6. Error Handling ( try...except ) → Handles missing files, corrupted data, invalid input

 # Installation & How to Run
 1. Requirements
    - Python 3.7 or higher
    - No external packages needed (uses only built-in modules)
 2. Run the App
    - Open terminal / command prompt
    - Navigate to the project folder
 3. Run
    - Create: Make a new schedule / semester
    - Manage: Add/remove/edit/sort/view subjects inside schedule
    - Search: Find any subject, instructor or room
    - Save & Exit: Saves everything automatically
   # Youtube Link
   https://youtu.be/Oljg5U5QegQ?si=Mc2wYK4m37G5MU2S 
 # Author
 STUDENT: SECILLANO, MICHELLE ANNE S.
 Section: BSCS 1B
 Instructor: ALLAN IBO JR.
 Course: INTERMEDIATE PROGRAMMING (Final Project)
 Instructor: ALLAN IBO JR.
 FINAL PROJECT