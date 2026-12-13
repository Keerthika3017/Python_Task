import os
import datetime as dt
import calendar as c
import webbrowser as wb
import winsound
import pyttsx3
import qrcode
tasks = []
def show_menu():
    print("\n=========================")
    print(" SMART STUDENT ASSISTANT")
    print("=========================")
    print("1. Add Study Task")
    print("2. View All Tasks")
    print("3. Search Task")
    print("4. Update Task")
    print("5. Delete Task")
    print("6. Display Current Date and Time")
    print("7. Display Monthly Calendar")
    print("8. Check Pending and Overdue Tasks")
    print("9. Voice Assistant")
    print("10. Desktop Notification")
    print("11. Play Alert Sound")
    print("12. Open Educational Websites")
    print("13. Generate QR Code")
    print("14. File Handling Operations")
    print("15. Exit")
    print("=========================")
def add_task():
    name = input("Enter Task name: ")
    due_date = input("Enter Due Date (DD-MM-YYYY): ")
    tasks.append({"name": name, "due_date": due_date})
    print("Task Added Successfully!")
def view_tasks():
    if len(tasks) == 0:
        print("No tasks available.")
    else:
        for i, task in enumerate(tasks, start=1):
            print(f"{i}. {task['name']} (Due: {task['due_date']})")
def search_task():
    keyword = input("Search task name: ").lower()
    found = False
    for task in tasks:
        if keyword in task["name"].lower():
            print(f"- {task['name']} (Due: {task['due_date']})")
            found = True
    if not found:
        print("No matching task found.")
def update_task():
    view_tasks()
    if len(tasks) == 0:
        return
    try:
        n = int(input("Enter task number to update: "))
        if 1 <= n <= len(tasks):
            new_name = input("Enter new task name: ")
            new_date = input("Enter new due date (DD-MM-YYYY): ")
            tasks[n - 1]["name"] = new_name
            tasks[n - 1]["due_date"] = new_date
            print("Task updated successfully!")
        else:
            print("Invalid task number.")
    except ValueError:
        print("Please enter a valid number.")
def delete_task():
    view_tasks()
    if len(tasks) == 0:
        return
    try:
        n = int(input("Enter task number to delete: "))
        if 1 <= n <= len(tasks):
            removed = tasks.pop(n - 1)
            print(f"Deleted '{removed['name']}' successfully!")
        else:
            print("Invalid task number.")
    except ValueError:
        print("Please enter a valid number.")
def check_pending_overdue():
    if len(tasks) == 0:
        print("No tasks available.")
        return
    today = dt.date.today()
    for task in tasks:
        try:
            due = dt.datetime.strptime(task["due_date"], "%d-%m-%Y").date()
            if due < today:
                print(f"[OVERDUE] {task['name']} - Due: {task['due_date']}")
            else:
                print(f"[PENDING] {task['name']} - Due: {task['due_date']}")
        except ValueError:
            print(f"[INVALID DATE] {task['name']} - {task['due_date']}")
def file_operations():
    print("1. Save tasks to tasks.txt")
    print("2. Load/View tasks from tasks.txt")
    sub = input("Choose (1 or 2): ")
    if sub == "1":
        with open("tasks.txt", "w") as f:
            for task in tasks:
                f.write(f"{task['name']} | {task['due_date']}\n")
        print("Tasks saved to tasks.txt!")
    elif sub == "2":
        if os.path.exists("tasks.txt"):
            with open("tasks.txt", "r") as f:
                content = f.read()
            if content.strip() == "":
                print("tasks.txt is empty.")
            else:
                print("\n--- Saved Tasks ---")
                print(content)
        else:
            print("No tasks.txt file found yet.")
    else:
        print("Invalid option.")
while True:
    show_menu()
    try:
        x = int(input("Enter Your choice (1-15): "))
    except ValueError:
        print("Please enter a number between 1 and 15.")
        continue
    if x == 1:
        print("1. Add Study Task")
        add_task()
    elif x == 2:
        print("2. View All Tasks")
        view_tasks()
    elif x == 3:
        print("3. Search Task")
        search_task()
    elif x == 4:
        print("4. Update Task")
        update_task()
    elif x == 5:
        print("5. Delete Task")
        delete_task()
    elif x == 6:
        print("6. Display Current Date and Time")
        now = dt.datetime.now()
        print("Current Date:", now.strftime("%d-%m-%Y"))
        print("Current Time:", now.strftime("%I:%M %p"))
    elif x == 7:
        print("7. Display Monthly Calendar")
        try:
            month = int(input("Enter month (1-12): "))
            year = int(input("Enter year (e.g., 2026): "))
            if 1 <= month <= 12:
                print(c.month(year, month))
            else:
                print("Month must be between 1 and 12.")
        except ValueError:
            print("Please enter valid numbers.")
    elif x == 8:
        print("8. Check Pending and Overdue Tasks")
        check_pending_overdue()
    elif x == 9:
        print("9. Voice Assistant")
        engine = pyttsx3.init()
        engine.setProperty("rate", 130)
        if len(tasks) > 0:
            engine.say(f"You have {len(tasks)} tasks pending.")
        else:
            engine.say("You have no pending tasks.")
        engine.runAndWait()
    elif x == 10:
        print("10. Desktop Notification")
        print(f"Reminder: You currently have {len(tasks)} task(s) in your list.")
        winsound.MessageBeep(winsound.MB_OK)
    elif x == 11:
        print("11. Play Alert Sound")
        print("Tasks are pending!")
        winsound.MessageBeep(winsound.MB_ICONEXCLAMATION)
    elif x == 12:
        print("12. Open Educational Websites")
        wb.open_new_tab("https://www.magnetbrains.com")
    elif x == 13:
        print("13. Generate QR Code")
        website = "https://www.magnetbrains.com"
        img = qrcode.make(website)
        img.save("qrcode.png")
        print("QR Code Generated and saved as qrcode.png!")
    elif x == 14:
        print("14. File Handling Operations")
        file_operations()
    elif x == 15:
        print("Thank you for using SMART STUDENT ASSISTANT!")
        break
    else:
        print("Choice not found. Please pick 1 to 15.")