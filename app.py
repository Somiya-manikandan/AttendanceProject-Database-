import streamlit as st
import sqlite3
from datetime import date

# ---------------- DATABASE ---------------- #

conn = sqlite3.connect("attendance.db", check_same_thread=False)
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

# ---------------- UI ---------------- #

st.set_page_config(page_title="Attendance System", layout="centered")
st.title("📘 Simple Attendance System")

# -------- Add Student -------- #

st.subheader("Add Student")

student_name = st.text_input("Enter Student Name")

if st.button("Add Student"):
    if student_name:
        cursor.execute("INSERT INTO students (name) VALUES (?)", (student_name,))
        conn.commit()
        st.success("Student Added Successfully!")
    else:
        st.error("Please enter student name")

# -------- Show Students -------- #

st.subheader("Student List")

cursor.execute("SELECT * FROM students")
students = cursor.fetchall()

st.table(students)

# -------- Mark Attendance -------- #

st.subheader("Mark Attendance")

student_id = st.number_input("Enter Student ID", min_value=1, step=1)
status = st.selectbox("Select Status", ["Present", "Absent"])

if st.button("Mark Attendance"):
    today = str(date.today())
    cursor.execute(
        "INSERT INTO attendance (student_id, date, status) VALUES (?, ?, ?)",
        (student_id, today, status)
    )
    conn.commit()
    st.success("Attendance Marked Successfully!")

# -------- Show Attendance -------- #

st.subheader("Attendance Records")

cursor.execute("""
    SELECT students.name, attendance.date, attendance.status
    FROM attendance
    JOIN students ON students.id = attendance.student_id
""")

attendance = cursor.fetchall()

st.table(attendance)