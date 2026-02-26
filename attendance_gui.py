import sqlite3
import tkinter as tk
from tkinter import messagebox
from datetime import date

# ---------------- DATABASE ---------------- #

conn = sqlite3.connect("attendance.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS attendance (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    student_id INTEGER,
    date TEXT,
    status TEXT,
    FOREIGN KEY(student_id) REFERENCES students(id)
)
""")

conn.commit()

# ---------------- FUNCTIONS ---------------- #

def add_student():
    name = name_entry.get()
    if name == "":
        messagebox.showerror("Error", "Enter student name")
        return

    cursor.execute("INSERT INTO students (name) VALUES (?)", (name,))
    conn.commit()
    messagebox.showinfo("Success", "Student Added")
    name_entry.delete(0, tk.END)
    view_students()


def mark_attendance():
    student_id = id_entry.get()
    status = status_var.get()
    today = str(date.today())

    if student_id == "":
        messagebox.showerror("Error", "Enter Student ID")
        return

    cursor.execute(
        "INSERT INTO attendance (student_id, date, status) VALUES (?, ?, ?)",
        (student_id, today, status)
    )
    conn.commit()
    messagebox.showinfo("Success", "Attendance Marked")


def view_students():
    student_list.delete(0, tk.END)
    cursor.execute("SELECT * FROM students")
    rows = cursor.fetchall()
    for row in rows:
        student_list.insert(tk.END, row)


def view_attendance():
    attendance_list.delete(0, tk.END)
    cursor.execute("""
        SELECT students.name, attendance.date, attendance.status
        FROM attendance
        JOIN students ON students.id = attendance.student_id
    """)
    rows = cursor.fetchall()
    for row in rows:
        attendance_list.insert(tk.END, row)


# ---------------- GUI ---------------- #

root = tk.Tk()
root.title("Simple Attendance System")
root.geometry("650x550")
root.configure(bg="#2E2E2E")   # Dark Grey Background

# ----- Styles -----
label_style = {"bg": "#2E2E2E", "fg": "white", "font": ("Arial", 14, "bold")}
entry_style = {"bg": "#3E3E3E", "fg": "white", "insertbackground": "white"}
button_style = {"bg": "#555555", "fg": "white", "activebackground": "#777777", "width": 20}
listbox_style = {"bg": "#3E3E3E", "fg": "white", "width": 60}

# Add Student Section
tk.Label(root, text="Add Student", **label_style).pack(pady=10)

name_entry = tk.Entry(root, **entry_style)
name_entry.pack(pady=5)

tk.Button(root, text="Add Student", command=add_student, **button_style).pack(pady=5)

student_list = tk.Listbox(root, **listbox_style)
student_list.pack(pady=5)

tk.Button(root, text="Refresh Students", command=view_students, **button_style).pack(pady=5)

# Mark Attendance Section
tk.Label(root, text="Mark Attendance", **label_style).pack(pady=15)

id_entry = tk.Entry(root, **entry_style)
id_entry.pack(pady=5)

status_var = tk.StringVar()
status_var.set("Present")

tk.OptionMenu(root, status_var, "Present", "Absent").pack(pady=5)

tk.Button(root, text="Mark Attendance", command=mark_attendance, **button_style).pack(pady=5)

attendance_list = tk.Listbox(root, **listbox_style)
attendance_list.pack(pady=5)

tk.Button(root, text="View Attendance", command=view_attendance, **button_style).pack(pady=5)

root.mainloop()
conn.close()