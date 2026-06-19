import streamlit as st
import json
from pathlib import Path
from abc import ABC, abstractmethod

st.set_page_config(page_title="EduTrack Pro", page_icon="🎓", layout="centered")

database = "school_data.json"
data = {"students": [], "teachers": []}

if Path(database).exists():
    with open(database, "r") as f:
        content = f.read()
        if content:
            data = json.loads(content)

def save_data():
    with open(database, "w") as f:
        json.dump(data, f, indent=4)

class Person(ABC):
    @abstractmethod
    def register(self): pass

class Student(Person):
    def register(self, name, age, email, roll):
        if not ("@" in email and "." in email):
            return False, "Invalid email format."
        if any(s["roll_number"] == roll for s in data["students"]):
            return False, "Roll number already exists."
        data["students"].append({"name": name, "age": age, "email": email, "roll_number": roll, "grades": {}})
        save_data()
        return True, "Student registered successfully!"

class Teacher(Person):
    def register(self, name, age, email, subject, emp_id):
        if not ("@" in email and "." in email):
            return False, "Invalid email format."
        if any(t["employee_id"] == emp_id for t in data["teachers"]):
            return False, "Employee ID already exists."
        data["teachers"].append({"name": name, "age": age, "email": email, "subject": subject, "employee_id": emp_id})
        save_data()
        return True, "Teacher registered successfully!"

st.title("🎓 EduTrack Management System")
menu = ["Register Student", "Register Teacher", "Add Grades", "View Records"]
choice = st.sidebar.selectbox("Navigation", menu)

if choice == "Register Student":
    st.subheader("Add New Student")
    with st.form("student_form"):
        name = st.text_input("Name")
        age = st.number_input("Age", 5, 100)
        email = st.text_input("Email")
        roll = st.text_input("Roll Number")
        if st.form_submit_button("Register"):
            success, msg = Student().register(name, age, email, roll)
            if success: st.success(msg)
            else: st.error(msg)

elif choice == "Register Teacher":
    st.subheader("Add New Teacher")
    with st.form("teacher_form"):
        name = st.text_input("Name")
        age = st.number_input("Age", 20, 80)
        email = st.text_input("Email")
        sub = st.text_input("Subject")
        eid = st.text_input("Employee ID")
        if st.form_submit_button("Register"):
            success, msg = Teacher().register(name, age, email, sub, eid)
            if success: st.success(msg)
            else: st.error(msg)

elif choice == "Add Grades":
    roll = st.selectbox("Select Student", [s["roll_number"] for s in data["students"]])
    subj = st.text_input("Subject")
    marks = st.number_input("Marks", 0.0, 100.0)
    if st.button("Update Grade"):
        for s in data["students"]:
            if s["roll_number"] == roll:
                s["grades"][subj] = marks
                save_data()
                st.success("Grade added!")

elif choice == "View Records":
    st.subheader("Database Overview")
    tab1, tab2 = st.tabs(["Students", "Teachers"])
    with tab1: st.json(data["students"])
    with tab2: st.json(data["teachers"])