
import tkinter as tk
from tkinter import ttk, messagebox
import json
import os
import math

# ---------------- APPLICATION SETTINGS ----------------

root = tk.Tk()
root.title("Smart Student Assistant")
root.geometry("850x620")
root.configure(bg="#F1F5F9")
root.minsize(750, 550)

DATA_FILE = "tasks.json"

# ---------------- COLORS ----------------

BG = "#F1F5F9"
NAVY = "#172554"
BLUE = "#2563EB"
WHITE = "#FFFFFF"
TEXT = "#1E293B"
GREEN = "#16A34A"

# ---------------- MAIN HEADING ----------------

header = tk.Frame(root, bg=NAVY, height=100)
header.pack(fill="x")

tk.Label(
    header,
    text="SMART STUDENT ASSISTANT",
    font=("Arial", 23, "bold"),
    bg=NAVY,
    fg=WHITE
).pack(pady=(18, 3))

tk.Label(
    header,
    text="MNNIT Student Dashboard ",
    font=("Arial", 11),
    bg=NAVY,
    fg="#BFDBFE"
).pack()

# ---------------- NOTEBOOK / TABS ----------------

style = ttk.Style()
style.theme_use("clam")
style.configure(
    "TNotebook",
    background=BG,
    borderwidth=0
)
style.configure(
    "TNotebook.Tab",
    padding=[18, 10],
    font=("Arial", 10, "bold")
)

notebook = ttk.Notebook(root)
notebook.pack(fill="both", expand=True, padx=20, pady=20)

attendance_tab = tk.Frame(notebook, bg=BG)
sgpa_tab = tk.Frame(notebook, bg=BG)
todo_tab = tk.Frame(notebook, bg=BG)
timer_tab = tk.Frame(notebook, bg=BG)

notebook.add(attendance_tab, text="Attendance")
notebook.add(sgpa_tab, text="SGPA Calculator")
notebook.add(todo_tab, text="To-Do List")
notebook.add(timer_tab, text="Study Timer")


def heading(parent, title, subtitle):
    tk.Label(
        parent,
        text=title,
        font=("Arial", 21, "bold"),
        bg=BG,
        fg=NAVY
    ).pack(pady=(20, 5))

    tk.Label(
        parent,
        text=subtitle,
        font=("Arial", 10),
        bg=BG,
        fg="#64748B"
    ).pack(pady=(0, 15))


def make_entry(parent, label):
    tk.Label(
        parent,
        text=label,
        font=("Arial", 11, "bold"),
        bg=BG,
        fg=TEXT
    ).pack(pady=(8, 3))

    entry = tk.Entry(
        parent,
        font=("Arial", 12),
        width=25,
        justify="center",
        relief="solid",
        bd=1
    )
    entry.pack(pady=3)
    return entry


def make_button(parent, text, command):
    return tk.Button(
        parent,
        text=text,
        command=command,
        bg=BLUE,
        fg=WHITE,
        activebackground=NAVY,
        activeforeground=WHITE,
        font=("Arial", 11, "bold"),
        relief="flat",
        padx=18,
        pady=8,
        cursor="hand2"
    )


# ---------------- 1. ATTENDANCE CALCULATOR ----------------

heading(
    attendance_tab,
    "Attendance Calculator",
    "Calculate your attendance percentage and plan your classes."
)

attended_entry = make_entry(
    attendance_tab, "Classes Attended"
)

total_entry = make_entry(
    attendance_tab, "Total Classes"
)

attendance_result = tk.Label(
    attendance_tab,
    text="Your result will appear here",
    font=("Arial", 12, "bold"),
    bg=BG,
    fg=BLUE,
    wraplength=650
)
attendance_result.pack(pady=15)


def calculate_attendance():
    try:
        attended = int(attended_entry.get())
        total = int(total_entry.get())

        if total <= 0 or attended < 0 or attended > total:
            raise ValueError

        percentage = (attended / total) * 100
        target = 75

        if percentage >= target:
            can_miss = math.floor(attended / 0.75 - total)
            result = (
                f"Attendance: {percentage:.2f}%\n"
                f"Great! You have reached 75%.\n"
                f"You can miss approximately {can_miss} "
                f"consecutive classes and remain at 75%."
            )
        else:
            needed = math.ceil(
                (target * total - 100 * attended) /
                (100 - target)
            )
            result = (
                f"Attendance: {percentage:.2f}%\n"
                f"You need to attend the next {needed} "
                f"classes consecutively to reach 75%."
            )

        attendance_result.config(text=result)

    except ValueError:
        messagebox.showerror(
            "Invalid Input",
            "Enter valid class numbers. Attended classes "
            "cannot exceed total classes."
        )


make_button(
    attendance_tab,
    "Calculate Attendance",
    calculate_attendance
).pack(pady=10)


# ---------------- 2. SGPA CALCULATOR ----------------

heading(
    sgpa_tab,
    "SGPA Calculator",
    "Enter subject credits and grade points."
)

sgpa_frame = tk.Frame(sgpa_tab, bg=BG)
sgpa_frame.pack(pady=10)

tk.Label(
    sgpa_frame, text="Subject",
    font=("Arial", 10, "bold"), bg=BG
).grid(row=0, column=0, padx=15)

tk.Label(
    sgpa_frame, text="Credits",
    font=("Arial", 10, "bold"), bg=BG
).grid(row=0, column=1, padx=15)

tk.Label(
    sgpa_frame, text="Grade Points",
    font=("Arial", 10, "bold"), bg=BG
).grid(row=0, column=2, padx=15)

credit_entries = []
grade_entries = []

for i in range(5):
    tk.Label(
        sgpa_frame,
        text=f"Subject {i + 1}",
        bg=BG,
        fg=TEXT
    ).grid(row=i + 1, column=0, pady=7)

    credit = tk.Entry(sgpa_frame, width=12, justify="center")
    credit.grid(row=i + 1, column=1, padx=10)

    grade = tk.Entry(sgpa_frame, width=12, justify="center")
    grade.grid(row=i + 1, column=2, padx=10)

    credit_entries.append(credit)
    grade_entries.append(grade)

sgpa_result = tk.Label(
    sgpa_tab,
    text="Your SGPA will appear here",
    font=("Arial", 14, "bold"),
    bg=BG,
    fg=GREEN
)
sgpa_result.pack(pady=15)


def calculate_sgpa():
    try:
        total_credits = 0
        weighted_points = 0

        for credit_box, grade_box in zip(
            credit_entries, grade_entries
        ):
            credit_text = credit_box.get().strip()
            grade_text = grade_box.get().strip()

            if not credit_text and not grade_text:
                continue

            if not credit_text or not grade_text:
                raise ValueError

            credit = float(credit_text)
            grade = float(grade_text)

            if credit <= 0 or grade < 0 or grade > 10:
                raise ValueError

            total_credits += credit
            weighted_points += credit * grade

        if total_credits == 0:
            raise ValueError

        sgpa = weighted_points / total_credits

        sgpa_result.config(
            text=f"Your SGPA: {sgpa:.2f} / 10"
        )

    except ValueError:
        messagebox.showerror(
            "Invalid Input",
            "Enter valid credits and grade points "
            "(grade points must be between 0 and 10)."
        )


make_button(
    sgpa_tab,
    "Calculate SGPA",
    calculate_sgpa
).pack(pady=5)


# ---------------- 3. TO-DO LIST ----------------

heading(
    todo_tab,
    "My Task Manager",
    "Organize assignments, projects and daily tasks."
)

task_entry = tk.Entry(
    todo_tab,
    width=35,
    font=("Arial", 12),
    relief="solid",
    bd=1
)
task_entry.pack(pady=10)

task_list = tk.Listbox(
    todo_tab,
    width=65,
    height=10,
    font=("Arial", 11),
    selectbackground=BLUE,
    relief="solid",
    bd=1
)
task_list.pack(pady=10)


def load_tasks():
    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE, "r") as file:
                tasks = json.load(file)

            for task in tasks:
                task_list.insert(tk.END, task)

        except (json.JSONDecodeError, OSError):
            messagebox.showwarning(
                "Tasks",
                "Could not load saved tasks."
            )


def save_tasks():
    tasks = task_list.get(0, tk.END)

    with open(DATA_FILE, "w") as file:
        json.dump(list(tasks), file, indent=4)


def add_task():
    task = task_entry.get().strip()

    if task:
        task_list.insert(tk.END, task)
        task_entry.delete(0, tk.END)
        save_tasks()
    else:
        messagebox.showwarning(
            "Empty Task",
            "Please enter a task first."
        )


def delete_task():
    selected = task_list.curselection()

    if selected:
        task_list.delete(selected[0])
        save_tasks()
    else:
        messagebox.showwarning(
            "Selection",
            "Please select a task to delete."
        )


def complete_task():
    selected = task_list.curselection()

    if selected:
        index = selected[0]
        task = task_list.get(index)

        if not task.startswith("✓ "):
            task_list.delete(index)
            task_list.insert(index, "✓ " + task)
            save_tasks()
    else:
        messagebox.showwarning(
            "Selection",
            "Select a task first."
        )


todo_buttons = tk.Frame(todo_tab, bg=BG)
todo_buttons.pack(pady=10)

make_button(
    todo_buttons, "Add Task", add_task
).grid(row=0, column=0, padx=5)

make_button(
    todo_buttons, "Complete", complete_task
).grid(row=0, column=1, padx=5)

make_button(
    todo_buttons, "Delete", delete_task
).grid(row=0, column=2, padx=5)

load_tasks()


# ---------------- 4. STUDY TIMER ----------------

heading(
    timer_tab,
    "Focus Study Timer",
    "Set a study duration and concentrate on your work."
)

timer_entry = make_entry(
    timer_tab, "Study Duration (Minutes)"
)

timer_display = tk.Label(
    timer_tab,
    text="25:00",
    font=("Arial", 45, "bold"),
    bg=BG,
    fg=BLUE
)
timer_display.pack(pady=20)

remaining_seconds = 1500
timer_running = False


def update_timer():
    global remaining_seconds, timer_running

    minutes = remaining_seconds // 60
    seconds = remaining_seconds % 60

    timer_display.config(
        text=f"{minutes:02d}:{seconds:02d}"
    )

    if remaining_seconds > 0 and timer_running:
        remaining_seconds -= 1
        root.after(1000, update_timer)
    elif remaining_seconds == 0:
        timer_running = False
        messagebox.showinfo(
            "Study Session",
            "Congratulations! Your study session is complete."
        )


def start_timer():
    global remaining_seconds, timer_running

    if timer_running:
        return

    if remaining_seconds <= 0:
        set_timer()

    if remaining_seconds > 0:
        timer_running = True
        update_timer()


def pause_timer():
    global timer_running
    timer_running = False


def set_timer():
    global remaining_seconds, timer_running

    timer_running = False

    try:
        minutes = int(timer_entry.get())

        if minutes <= 0 or minutes > 600:
            raise ValueError

        remaining_seconds = minutes * 60

        timer_display.config(
            text=f"{minutes:02d}:00"
        )

    except ValueError:
        messagebox.showerror(
            "Invalid Duration",
            "Enter a number of minutes between 1 and 600."
        )


timer_buttons = tk.Frame(timer_tab, bg=BG)
timer_buttons.pack(pady=10)

make_button(
    timer_buttons, "Set Timer", set_timer
).grid(row=0, column=0, padx=5)

make_button(
    timer_buttons, "Start", start_timer
).grid(row=0, column=1, padx=5)

make_button(
    timer_buttons, "Pause", pause_timer
).grid(row=0, column=2, padx=5)


# ---------------- FOOTER ----------------

footer = tk.Label(
    root,
    text="Developed with Python | Smart Student Assistant",
    font=("Arial", 9),
    bg=BG,
    fg="#64748B"
)
footer.pack(pady=(0, 10))

# ---------------- RUN APPLICATION ----------------

root.mainloop()
