"""
Module containing all class definitions for the Student Organizer
"""
from datetime import datetime

class ClassSchedule:
    """Represents a single class schedule entry
    
    Attributes:
        subject (str): Name of the subject
        day (str): Day of the week (e.g. Monday, Tuesday)
        time (str): Class time (e.g. 08:00 AM - 09:30 AM)
        room (str): Room number or location
        instructor (str): Name of the instructor
    """
    def __init__(self, subject, day, time, room, instructor):
        self.subject = subject
        self.day = day
        self.time = time
        self.room = room
        self.instructor = instructor

    def to_dict(self):
        """Convert object to dictionary for JSON storage"""
        return {
            "subject": self.subject,
            "day": self.day,
            "time": self.time,
            "room": self.room,
            "instructor": self.instructor
        }

class Assignment:
    """Represents a single assignment or task
    
    Attributes:
        title (str): Name of the assignment
        subject (str): Subject the assignment belongs to
        deadline (datetime): Due date and time
        is_completed (bool): Status of the task
    """
    def __init__(self, title, subject, deadline_str):
        self.title = title
        self.subject = subject
        self.deadline = datetime.strptime(deadline_str, "%Y-%m-%d %H:%M")
        self.is_completed = False

    def mark_completed(self):
        """Set task status to completed"""
        self.is_completed = True

    def to_dict(self):
        """Convert object to dictionary for JSON storage"""
        return {
            "title": self.title,
            "subject": self.subject,
            "deadline": self.deadline.strftime("%Y-%m-%d %H:%M"),
            "is_completed": self.is_completed
        }

class GradeRecord:
    """Represents a grade entry for a subject
    
    Attributes:
        subject (str): Name of the subject
        grade (float): Grade obtained
        units (int): Number of units for the subject
    """
    def __init__(self, subject, grade, units):
        self.subject = subject
        self.grade = float(grade)
        self.units = int(units)

    def to_dict(self):
        """Convert object to dictionary for JSON storage"""
        return {
            "subject": self.subject, "grade": self.grade, "units": self.units
        }

class Note:
    """Represents a quick note or reminder
    
    Attributes:
        content (str): Text content of the note
        date_created (str): Date the note was added
    """
    def __init__(self, content):
        self.content = content
        self.date_created = datetime.now().strftime("%Y-%m-%d %H:%M")

    def to_dict(self):
        """Convert object to dictionary for JSON storage"""
        return {
            "content": self.content,
            "date_created": self.date_created
        }