# Software Bug Tracking System (SBTS)
# Phase 1–3 Combined Project

import csv
import pickle
import os
from datetime import datetime

BUG_FILE = "bugs.csv"
USER_FILE = "users.pkl"

def load_bugs():
    bugs = {}
    if os.path.exists(BUG_FILE):
        with open(BUG_FILE, newline="") as file:
            reader = csv.DictReader(file)
            for row in reader:
                bug_id = int(row["id"])
                bugs[bug_id] = {
                    "title": row["title"],
                    "desc": row["desc"],
                    "priority": int(row["priority"]),
                    "status": row["status"],
                    "reported_by": row["reported_by"],
                    "assignees": set(),
                    "comments": [],
                    "resolution_time": None
                }
    else:
        bugs = {
            1: {"title": "Login Error", "desc": "App crashes on login", "priority": 4, "status": "New", "reported_by": "tester1", "assignees": set(), "comments": [], "resolution_time": None},
            2: {"title": "Button Hidden", "desc": "Submit button not visible", "priority": 2, "status": "Assigned", "reported_by": "tester1", "assignees": set(), "comments": [], "resolution_time": None},
        }
        save_bugs(bugs)
    return bugs


def save_bugs(bugs):
    with open(BUG_FILE, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["id", "title", "desc", "priority", "status", "reported_by"])
        for bug_id, bug in bugs.items():
            writer.writerow([bug_id, bug["title"], bug["desc"], bug["priority"], bug["status"], bug["reported_by"]])


def load_users():
    if os.path.exists(USER_FILE):
        with open(USER_FILE, "rb") as f:
            users = pickle.load(f)
    else:
        users = {}
    return users


def save_users(users):
    with open(USER_FILE, "wb") as f:
        pickle.dump(users, f)

def generate_bug_id(bugs):
    return max(bugs.keys(), default=0) + 1


 # ~TESTER FUNCTIONS~
def report_bug(bugs, user):
    print("\n Report a Bug")
    title = input("Enter the Bug Title: ").strip().title()
    desc = input("Enter the Bug Description: ").strip()
    while True:
        try:
            priority = int(input("Enter the Priority between (1-5): "))
            if 1 <= priority <= 5:
                break
            else:
                print("Priority must be between 1 to 5")
        except ValueError:
            print("Enter a number only...")
    bug_id = generate_bug_id(bugs)
    bugs[bug_id] = {
        "title": title,
        "desc": desc,
        "priority": priority,
        "status": "New",
        "reported_by": user,
        "assignees": set(),
        "comments": [],
        "resolution_time": None
    }
    save_bugs(bugs)
    print(f"Bug #{bug_id} reported successfully.\n")

def view_my_bugs(bugs, user):
    print("\n My Reported Bugs is.......")
    found = False
    for bug_id, bug in bugs.items():
        if bug["reported_by"] == user:
            found = True
            print(f"ID: {bug_id} | Title: {bug['title']} | Priority: {bug['priority']} | Status: {bug['status']}")
    if not found:
        print("You have not reported any bugs yet..\n")

def add_comment(bugs, user):
    print("\n Add Comment")
    try:
        bug_id = int(input("Enter Bug ID: "))
        if bug_id in bugs:
            comment = input("Enter your comment: ")
            bugs[bug_id]["comments"].append((user, comment))
            print("Comment added successfully!!!\n")
        else:
            print("Invalid Bug ID.\n")
    except ValueError:
        print("Enter a valid number.\n")


# DEVELOPER FUNCTIONS
def claim_bug(bugs, user, users):
    print("\n Claim Bug")
    try:
        bug_id = int(input("Enter Bug ID: "))
        if bug_id in bugs:
            bug = bugs[bug_id]
            if bug["status"] == "Resolved":
                print("This bug is already resolved.\n")
                return
            bug["assignees"].add(user)
            bug["status"] = "Assigned"
            users.setdefault(user, {"assigned_bugs": set()})
            users[user]["assigned_bugs"].add(bug_id)
            print(f"Bug #{bug_id} claimed by {user}\n")
        else:
            print("Invalid Bug ID.\n")
    except ValueError:
        print("Enter a number.\n")

def update_status(bugs, user):
    print("\n Update Bug Status")
    try:
        bug_id = int(input("Enter Bug ID: "))
        if bug_id in bugs:
            new_status = input("Enter new status (New / Assigned / In Progress / Resolved): ").title()
            bugs[bug_id]["status"] = new_status
            print("Status updated successfully!!!\n")
        else:
            print("Bug not found.\n")
    except ValueError:
        print("Enter a valid number.\n")

def view_assigned_bugs(bugs, user):
    print("\n Your Assigned Bugs")
    found = False
    for bug_id, bug in bugs.items():
        if user in bug["assignees"]:
            found = True
            print(f"ID: {bug_id} | Title: {bug['title']} | Status: {bug['status']}")
    if not found:
        print("No bugs assigned to you yet..\n")

def resolve_bug(bugs, user):
    print("\n Resolve Bug")
    try:
        bug_id = int(input("Enter Bug ID: "))
        if bug_id in bugs:
            days = int(input("Days taken to resolve: "))
            bugs[bug_id]["status"] = "Resolved"
            bugs[bug_id]["resolution_time"] = days
            print(f"Bug #{bug_id} resolved in {days} days.\n")
        else:
            print("Invalid Bug ID.\n")
    except ValueError:
        print("Enter a number.\n")


#MANAGER FUNCTIONS
def view_dashboard(bugs):
    print("\n Dashboard")
    total = len(bugs)
    resolved = sum(1 for b in bugs.values() if b["status"] == "Resolved")
    open_bugs = total - resolved
    print(f"Total Bugs: {total}")
    print(f"Open Bugs: {open_bugs}")
    print(f"Resolved Bugs: {resolved}\n")

def assign_bug(bugs):
    print("\nAssign Bug")
    try:
        bug_id = int(input("Enter Bug ID: "))
        dev = input("Enter Developer Username: ")
        if bug_id in bugs:
            bugs[bug_id]["assignees"].add(dev)
            bugs[bug_id]["status"] = "Assigned"
            print(f"Bug #{bug_id} assigned to {dev}\n")
        else:
            print("Invalid Bug ID.\n")
    except ValueError:
        print("Enter a number.\n")

def generate_report(bugs):
    print("\n Generate Report")
    filename = f"bug_report_{datetime.now().strftime('%Y%m%d')}.csv"
    with open(filename, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["ID", "Title", "Priority", "Status", "Reported By", "Assignees"])
        for bug_id, bug in bugs.items():
            writer.writerow([bug_id, bug["title"], bug["priority"], bug["status"], bug["reported_by"], ', '.join(bug["assignees"])])
    print(f"Report saved as {filename}\n")

def search_bug(bugs):
    print("\n Search Bugs ")
    keyword = input("Enter title keyword: ").lower()
    found = False
    for bug_id, bug in bugs.items():
        if keyword in bug["title"].lower():
            found = True
            print(f"ID: {bug_id} | Title: {bug['title']} | Status: {bug['status']}")
    if not found:
        print("No bugs found with that keyword.\n")

def main():
    bugs = load_bugs()
    users = load_users()


    print("\n Software Bug Tracking System (SBTS) ")
    while True:
        choice = input("\nEnter your choice (Tester / Developer / Manager or Quit): ").title().strip()
        if choice == "Quit":
            save_bugs(bugs)
            save_users(users)
            print("Data saved. Exiting program.")
            break

        user = input("Enter your username: ").strip()

        if choice == "Tester":
            while True:
                print("\n Tester Menu ")
                print("1. Report Bug")
                print("2. View My Bugs")
                print("3. Add Comment")
                print("4. Exit to Main Menu")
                choice = input("Choose an option: ").strip()
                if choice == "1":
                    report_bug(bugs, user)
                elif choice == "2":
                    view_my_bugs(bugs, user)
                elif choice == "3":
                    add_comment(bugs, user)
                elif choice == "4":
                    break
                else:
                    print("Invalid choice.\n")


        elif choice == "Developer":
            while True:
                print("\n Developer Menu ")
                print("1. Claim Bug")
                print("2. Update Status")
                print("3. View Assigned Bugs")
                print("4. Resolve Bug")
                print("5. Exit to Main Menu")
                choice = input("Choose an option: ").strip()
                if choice == "1":
                    claim_bug(bugs, user, users)
                elif choice == "2":
                    update_status(bugs, user)
                elif choice == "3":
                    view_assigned_bugs(bugs, user)
                elif choice == "4":
                    resolve_bug(bugs, user)
                elif choice == "5":
                    break
                else:
                    print("Invalid choice.\n")


        elif choice == "Manager":
            while True:
                print("\n Manager Menu ")
                print("1. View Dashboard")
                print("2. Assign Bug")
                print("3. Generate Report")
                print("4. Search Bug")
                print("5. Exit to Main Menu")
                choice = input("Choose an option: ").strip()
                if choice == "1":
                    view_dashboard(bugs)
                elif choice == "2":
                    assign_bug(bugs)
                elif choice == "3":
                    generate_report(bugs)
                elif choice == "4":
                    search_bug(bugs)
                elif choice == "5":
                    break
                else:
                    print("Invalid choice.\n")
        else:
            print("Invalid choice... Please choose Tester, Developer, or Manager.\n")

main()
