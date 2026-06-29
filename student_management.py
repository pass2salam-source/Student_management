import tkinter as tk
from tkinter import messagebox


class Student:
    def __init__(self, student_id, name, department):
        self.student_id = student_id
        self.name = name
        self.department = department

    def get_details(self):
        return f"ID: {self.student_id} | Name: {self.name} | Department: {self.department}"

class StudentManagementSystem:
    def __init__(self, root):
        self.root = root
        self.root.title("Student Management System")
        self.root.geometry("600x500")

        self.students = []

        # Labels
        tk.Label(root, text="Student ID").pack(pady=5)
        self.id_entry = tk.Entry(root)
        self.id_entry.pack()

        tk.Label(root, text="Student Name").pack(pady=5)
        self.name_entry = tk.Entry(root)
        self.name_entry.pack()

        tk.Label(root, text="Department").pack(pady=5)
        self.dept_entry = tk.Entry(root)
        self.dept_entry.pack()

        # Buttons
        tk.Button(root, text="Add Student",
                  command=self.add_student).pack(pady=5)

        tk.Button(root, text="Delete Selected Student",
                  command=self.delete_student).pack(pady=5)

        tk.Button(root, text="Clear Fields",
                  command=self.clear_fields).pack(pady=5)

        # Listbox
        self.student_listbox = tk.Listbox(root, width=70, height=12)
        self.student_listbox.pack(pady=10)

    def add_student(self):
        student_id = self.id_entry.get()
        name = self.name_entry.get()
        department = self.dept_entry.get()

        if student_id == "" or name == "" or department == "":
            messagebox.showerror("Error", "All fields are required!")
            return

        student = Student(student_id, name, department)
        self.students.append(student)

        self.student_listbox.insert(tk.END, student.get_details())

        self.clear_fields()

        messagebox.showinfo("Success", "Student added successfully!")

    def delete_student(self):
        selected = self.student_listbox.curselection()

        if not selected:
            messagebox.showerror("Error", "Select a student first!")
            return

        index = selected[0]

        self.student_listbox.delete(index)
        del self.students[index]

        messagebox.showinfo("Success", "Student deleted successfully!")

    def clear_fields(self):
        self.id_entry.delete(0, tk.END)
        self.name_entry.delete(0, tk.END)
        self.dept_entry.delete(0, tk.END)


root = tk.Tk()
app = StudentManagementSystem(root)
root.mainloop()