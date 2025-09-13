from tkinter import *
from tkinter import ttk, messagebox
import csv
import os

FILE_NAME = "students.csv"

# Save a row to the CSV file


def save_row(row):
    with open(FILE_NAME, "a", newline="") as file:
        csv.writer(file).writerow(row)

# Load all rows from the CSV file


def load_rows():
    if not os.path.exists(FILE_NAME):
        return []
    with open(FILE_NAME, newline="") as file:
        return list(csv.reader(file))


# Main window
window = Tk()
window.title("Student Grades Manager")
window.geometry("900x600")

# Input form
form_frame = Frame(window)
form_frame.pack(pady=10)

field_labels = ["Student ID", "Name", "Math", "English", "Science"]
entry_fields = []

for index, label_text in enumerate(field_labels):
    Label(form_frame, text=label_text).grid(row=0, column=index)
    entry_field = Entry(form_frame)
    entry_field.grid(row=1, column=index)
    entry_fields.append(entry_field)


def add_student():
    student_id, student_name, math_marks, english_marks, science_marks = [
        entry.get().strip() for entry in entry_fields
    ]

    if not all([student_id, student_name, math_marks, english_marks, science_marks]):
        messagebox.showwarning("Warning", "All fields are required!")
        return

    try:
        math_marks = float(math_marks)
        english_marks = float(english_marks)
        science_marks = float(science_marks)
    except ValueError:
        messagebox.showerror("Error", "Marks must be numbers")
        return

    row = [student_id, student_name, math_marks, english_marks, science_marks]

    student_table.insert("", END, values=row)
    save_row(row)

    for entry in entry_fields:
        entry.delete(0, END)

    messagebox.showinfo(
        "Success", f"Student {student_name} added successfully!")


Button(form_frame, text="Add Student", command=add_student).grid(
    row=1, column=len(field_labels))

# Table
table_frame = Frame(window)
table_frame.pack(pady=10, fill=BOTH, expand=True)

columns = ("Student ID", "Name", "Math", "English", "Science")
student_table = ttk.Treeview(table_frame, columns=columns, show="headings")

for col in columns:
    student_table.heading(col, text=col)
    student_table.column(col, width=120)

scrollbar = Scrollbar(table_frame, orient=VERTICAL,
                      command=student_table.yview)
student_table.configure(yscroll=scrollbar.set)
scrollbar.pack(side=RIGHT, fill=Y)
student_table.pack(fill=BOTH, expand=True)


def load_data_into_table():
    rows = load_rows()
    for row in rows:
        student_table.insert("", END, values=row)


load_data_into_table()

# Search
search_frame = Frame(window)
search_frame.pack(pady=10)

Label(search_frame, text="Search by ID or Name:").pack(side=LEFT, padx=5)
search_entry = Entry(search_frame)
search_entry.pack(side=LEFT, padx=5)


def search_student():
    query = search_entry.get().strip().lower()
    if not query:
        messagebox.showwarning("Warning", "Enter ID or Name to search")
        return

    for item in student_table.get_children():
        student_table.delete(item)

    for row in load_rows():
        if query in row[0].lower() or query in row[1].lower():
            student_table.insert("", END, values=row)


Button(search_frame, text="Search",
       command=search_student).pack(side=LEFT, padx=5)


def show_all_students():
    for item in student_table.get_children():
        student_table.delete(item)
    load_data_into_table()


Button(search_frame, text="Show All",
       command=show_all_students).pack(side=LEFT, padx=5)

# Statistics


def show_statistics():
    rows = load_rows()
    if not rows:
        messagebox.showinfo("Statistics", "No student data available")
        return

    math_scores = [float(row[2]) for row in rows]
    english_scores = [float(row[3]) for row in rows]
    science_scores = [float(row[4]) for row in rows]

    stats_message = (
        f"Math - Avg: {sum(math_scores)/len(math_scores):.2f}, "
        f"High: {max(math_scores)}, Low: {min(math_scores)}\n"
        f"English - Avg: {sum(english_scores)/len(english_scores):.2f}, "
        f"High: {max(english_scores)}, Low: {min(english_scores)}\n"
        f"Science - Avg: {sum(science_scores)/len(science_scores):.2f}, "
        f"High: {max(science_scores)}, Low: {min(science_scores)}"
    )

    messagebox.showinfo("Statistics", stats_message)


Button(window, text="Show Statistics", command=show_statistics).pack(pady=10)

# Run
window.mainloop()
