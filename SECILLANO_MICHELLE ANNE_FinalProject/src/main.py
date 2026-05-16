"""
CLI Student Organizer
A command-line application for students to manage daily school activities
"""
import os
from utils import load_data, save_data, get_valid_input
from models import ClassSchedule, Assignment, GradeRecord, Note

def clear_screen():
    """Clear the CLI screen for better readability"""
    os.system('cls' if os.name == 'nt' else 'clear')

def main_menu():
    """Display main menu and handle user selection"""
    while True:
        clear_screen()
        print("="*40)
        print("📚 CLI STUDENT ORGANIZER".center(40))
        print("="*40)
        print("1. Manage Class Schedule")
        print("2. Track Assignments")
        print("3. Calculate Grades / GWA")
        print("4. My Notes")
        print("5. Exit")
        print("-"*40)

        choice = get_valid_input("Enter your choice: ", int, [1,2,3,4,5])

        if choice == 1:
            schedule_menu()
        elif choice == 2:
            assignment_menu()
        elif choice == 3:
            grade_menu()
        elif choice == 4:
            notes_menu()
        elif choice == 5:
            print("\n✅ Data saved! Good luck with your studies!")
            break

# ------------------------------ SCHEDULE MODULE ------------------------------
def schedule_menu():
    """Class schedule management menu"""
    data = load_data()
    while True:
        print("\n" + "📅 CLASS SCHEDULE MANAGER".center(40, "-"))
        print("1. Add New Class")
        print("2. View All Schedules")
        print("3. Delete Class")
        print("4. Back to Main Menu")

        choice = get_valid_input("Enter choice: ", int, [1,2,3,4])
        if choice == 4: break

        if choice == 1:
            subj = input("Enter subject name: ")
            day = input("Enter day (e.g. Monday): ")
            time = input("Enter time (e.g. 08:00-09:30 AM): ")
            room = input("Enter room number: ")
            inst = input("Enter instructor name: ")
            
            new_class = ClassSchedule(subj, day, time, room, inst)
            data["schedules"].append(new_class.to_dict())
            save_data(data)
            print("✅ Class added successfully!")

        elif choice == 2:
            if not data["schedules"]:
                print("No schedules added yet!")
                continue
            # Sort schedule by day
            sorted_sched = sorted(data["schedules"], key=lambda x: x["day"])
            print("\n" + "YOUR CLASS SCHEDULE".center(40, "="))
            for s in sorted_sched:
                print(f"\n📖 {s['subject']}")
                print(f"📅 {s['day']} | ⏰ {s['time']}")
                print(f"📍 Room {s['room']} | 👨‍🏫 {s['instructor']}")

        elif choice == 3:
            if not data["schedules"]:
                print("No schedules to delete!")
                continue
            print("\n" + "SELECT CLASS TO DELETE".center(40, "="))
            for i, s in enumerate(data["schedules"], 1):
                print(f"{i}. 📖 {s['subject']}")
                print(f"   📅 {s['day']} | ⏰ {s['time']}")
                print(f"   📍 Room {s['room']} | 👨‍🏫 {s['instructor']}\n")
            idx = get_valid_input("Enter number of class to delete: ", int) - 1
            if 0 <= idx < len(data["schedules"]):
                del data["schedules"][idx]
                save_data(data)
                print("✅ Class deleted!")

# ------------------------------ ASSIGNMENT MODULE ------------------------------
def assignment_menu():
    """Assignment tracker menu"""
    data = load_data()
    while True:
        print("\n" + "✅ ASSIGNMENT TRACKER".center(40, "-"))
        print("1. Add New Assignment")
        print("2. View Pending Tasks")
        print("3. View Completed Tasks")
        print("4. Mark Task as Done")
        print("5. Back to Main Menu")

        choice = get_valid_input("Enter choice: ", int, [1,2,3,4,5])
        if choice == 5: break

        if choice == 1:
            title = input("Enter assignment title: ")
            subj = input("Enter subject: ")
            deadline = input("Enter deadline (YYYY-MM-DD HH:MM): ")
            new_task = Assignment(title, subj, deadline)
            data["assignments"].append(new_task.to_dict())
            save_data(data)
            print("✅ Assignment added!")

        # Advanced concept: List comprehension for filtering
        elif choice == 2:
            pending = [t for t in data["assignments"] if not t["is_completed"]]
            if not pending:
                print("🎉 No pending tasks! Great job!")
                continue
            # Sort by deadline
            pending_sorted = sorted(pending, key=lambda x: x["deadline"])
            print("\n" + "PENDING TASKS".center(40, "="))
            for i, t in enumerate(pending_sorted, 1):
                print(f"{i}. [{t['subject']}] {t['title']}")
                print(f"   ⏰ Due: {t['deadline']}\n")

        elif choice == 3:
            completed = [t for t in data["assignments"] if t["is_completed"]]
            print(f"\n✅ Completed Tasks ({len(completed)})")
            for t in completed:
                print(f"- {t['title']} ({t['subject']})")

        elif choice == 4:
            pending = [t for t in data["assignments"] if not t["is_completed"]]
            for i, t in enumerate(pending, 1):
                print(f"{i}. {t['title']}")
            idx = get_valid_input("Enter number of task to mark as done: ", int) - 1
            # Find original index in full list
            original_idx = data["assignments"].index(pending[idx])
            data["assignments"][original_idx]["is_completed"] = True
            save_data(data)
            print("✅ Task marked as completed!")

# ------------------------------ GRADE MODULE ------------------------------
def grade_menu():
    """Grade and GWA calculator menu"""
    data = load_data()
    while True:
        print("\n" + "📊 GRADE CALCULATOR".center(40, "-"))
        print("1. Add Grade")
        print("2. View All Grades")
        print("3. Calculate Overall GWA")
        print("4. Back to Main Menu")

        choice = get_valid_input("Enter choice: ", int, [1,2,3,4])
        if choice == 4: break

        if choice == 1:
            subj = input("Enter subject name: ")
            grade = get_valid_input("Enter grade: ", float)
            units = get_valid_input("Enter number of units: ", int)
            new_grade = GradeRecord(subj, grade, units)
            data["grades"].append(new_grade.to_dict())
            save_data(data)
            print("✅ Grade added!")

        elif choice == 2:
            for g in data["grades"]:
                print(f"📖 {g['subject']}: {g['grade']} | Units: {g['units']}")

        elif choice == 3:
            if not data["grades"]:
                print("No grades added yet!")
                continue
            total_weighted = sum(g["grade"] * g["units"] for g in data["grades"])
            total_units = sum(g["units"] for g in data["grades"])
            gwa = total_weighted / total_units
            print(f"\n🎓 Your Overall GWA is: {gwa:.2f}")

# ------------------------------ NOTES MODULE ------------------------------
def notes_menu():
    """Quick notes menu"""
    data = load_data()
    while True:
        print("\n" + "📝 MY NOTES".center(40, "-"))
        print("1. Add New Note")
        print("2. View All Notes")
        print("3. Delete Note")
        print("4. Back to Main Menu")

        choice = get_valid_input("Enter choice: ", int, [1,2,3,4])
        if choice == 4: break

        if choice == 1:
            content = input("Enter your note: ")
            new_note = Note(content)
            data["notes"].append(new_note.to_dict())
            save_data(data)
            print("✅ Note saved!")

        elif choice == 2:
            for i, n in enumerate(data["notes"], 1):
                print(f"\n{i}. {n['content']}")
                print(f"   📅 {n['date_created']}")

        elif choice == 3:
            for i, n in enumerate(data["notes"], 1):
                print(f"{i}. {n['content'][:30]}...")
            idx = get_valid_input("Enter number of note to delete: ", int) -1
            del data["notes"][idx]
            save_data(data)
            print("✅ Note deleted!")

if __name__ == "__main__":
    main_menu()
