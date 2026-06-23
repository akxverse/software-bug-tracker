# 🐛 Software Bug Tracking System (SBTS)

A command-line application to track, manage, and resolve software bugs —
with three roles: **Tester**, **Developer**, and **Manager**.

Built with Python using file handling (CSV + Pickle) for data persistence.

![Python](https://img.shields.io/badge/Python-3776AB?style=flat&logo=python&logoColor=white)
![CSV](https://img.shields.io/badge/Data-CSV-green?style=flat)
![CLI](https://img.shields.io/badge/Interface-CLI-blue?style=flat)

---

## 🚀 How to Run

```bash
# Clone the repo
git clone https://github.com/akxverse/software-bug-tracker.git

# Go into the folder
cd software-bug-tracker

# Run the program
python sbts.py
```

No installation needed. Just Python 3.

---

## 👥 Roles and Features

### 🧪 Tester
- Report a new bug with title, description, and priority (1–5)
- View all bugs reported by you
- Add comments to any bug

### 💻 Developer
- Claim a bug to work on
- Update bug status
- View all bugs assigned to you
- Mark a bug as resolved with days taken

### 📊 Manager
- View dashboard (total, open, resolved bugs)
- Assign bugs to specific developers
- Generate a dated CSV report of all bugs
- Search bugs by keyword

---

## 📁 Project Structure

```
software-bug-tracker/
├── sbts.py            # Main program
├── sample_bugs.csv    # Sample data to get started
├── .gitignore         # Ignores runtime files
└── README.md          # This file
```

---

## 💾 How Data is Saved

| File | What it stores |
|------|---------------|
| `bugs.csv` | All bug records (created on first run) |
| `users.pkl` | Developer assignment data |
| `bug_report_DATE.csv` | Auto-generated reports by manager |

---

## 🧠 What I Learned

- Building a multi-role CLI application in Python
- File handling with CSV and Pickle modules
- Using sets, dictionaries, and nested data structures
- Input validation and error handling
- Separating logic into functions by role

---

## 📌 Sample Usage

```
Enter your choice (Tester / Developer / Manager or Quit): Tester
Enter your username: akanksha

--- Tester Menu ---
1. Report Bug
2. View My Bugs
3. Add Comment
4. Exit to Main Menu
```

---

**By [Akanksha Singh](https://github.com/akxverse) · @akxverse**
