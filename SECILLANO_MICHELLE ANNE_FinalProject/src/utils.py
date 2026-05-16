"""
Helper module for file handling, input validation and utility functions
"""
import json
import os
from models import ClassSchedule, Assignment, GradeRecord, Note

DATA_PATH = "../data/user_data.json"

def ensure_data_folder():
    """Create data folder and JSON file if they don't exist"""
    os.makedirs(os.path.dirname(DATA_PATH), exist_ok=True)
    if not os.path.exists(DATA_PATH):
        initial_data = {
            "schedules": [],
            "assignments": [],
            "grades": [],
            "notes": []
        }
        save_data(initial_data)

def save_data(data):
    """Save all data to JSON file
    
    Args:
        data (dict): Dictionary containing all app data
    """
    with open(DATA_PATH, "w") as f:
        json.dump(data, f, indent=4)

def load_data():
    """Load and return all data from JSON file
    
    Returns:
        dict: All stored application data
    """
    ensure_data_folder()
    with open(DATA_PATH, "r") as f:
        return json.load(f)

def get_valid_input(prompt, input_type=str, valid_options=None):
    """Generic input validation function
    
    Args:
        prompt (str): Message to display to user
        input_type (type): Expected data type (str, int, float)
        valid_options (list, optional): List of allowed values
    
    Returns:
        Validated user input
    """
    while True:
        try:
            user_input = input_type(input(prompt))
            if valid_options and user_input not in valid_options:
                print(f"Invalid input! Please choose from: {valid_options}")
                continue
            return user_input
        except ValueError:
            print(f"Please enter a valid {input_type.__name__}!")