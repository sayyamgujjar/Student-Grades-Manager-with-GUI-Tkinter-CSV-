import tkinter as tk
from tkinter import ttk, messagebox
import csv, os

# CSV file name
FILE_NAME = "students.csv"

# Function: Load existing data
def load_data():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, newline="") as f:
            reader = csv.reader(f)
            for row in reader:
                if row:   # ignore empty rows
                    table.insert("", tk.END, values=row)

# Function: Save new student to CSV
def save_data(data):
    with open(FILE_NAME, "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(data)

# Function: Add student
def add_student():
    sid = entry_id.get().strip()
    name = entry_name.get().strip()
    math = entry_math.get().strip()
    eng = entry_eng.get().strip()
    sci = entry_sci.get().strip()

    if not (sid and name and math and eng and sci):
        messagebox.showwarning("Warning", "Please fill all fields")
        return

    row = [sid, name, math, eng, sci]
    table.insert("", tk.END, values=row)
    save_data(row)

    entry_id.delete(0, tk.END)
    entry_name.delete(0, tk.END)
    entry_math.delete(0, tk.END)
    entry_eng.delete(0, tk.END)
    entry_sci.delete(0, tk.END)

# Function: Search student
def search_student():
    key = search_box.get().strip().lower()
    for child in table.get_children():
        table.delete(child)
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, newline="") as f:
            reader = csv.reader(f)
            for row in reader:
                if key in row[0].lower() or key in row[1].lower():
                    table.insert("", tk.END, values=row)

# Function: Show statistics
def show_stats():
    math_scores, eng_scores, sci_scores = [], [], []
    for child in table.get_children():
        row = table.item(child)["values"]
        try:
            math_scores.append(int(row[2]))
            eng_scores.append(int(row[3]))
            sci_scores.append(int(row[4]))
        except:
            continue

    if not math_scores:
        messagebox.showinfo("Stats", "No data available")
        return

    msg = f"""
Math → Avg: {sum(math_scores)/len(math_scores):.2f}, 
       High: {max(math_scores)}, Low: {min(math_scores)}

English → Avg: {sum(eng_scores)/len(eng_scores):.2f}, 
          High: {max(eng_scores)}, Low: {min(eng_scores)}

Science → Avg: {sum(sci_scores)/len(sci_scores):.2f}, 
          High: {max(sci_scores)}, Low: {min(sci_scores)}
"""
    messagebox.showinfo("Statistics", msg)

# Main GUI window
root = tk.Tk()
root.title("Student Grades Manager")

# Input Frame
frame = tk.Frame(root)
frame.pack(pady=10)

tk.Label(frame, text="ID").grid(row=0, column=0)
tk.Label(frame, text="Name").grid(row=0, column=1)
tk.Label(frame, text="Math").grid(row=0, column=2)
tk.Label(frame, text="English").grid(row=0, column=3)
tk.Label(frame, text="Science").grid(row=0, column=4)

entry_id = tk.Entry(frame, width=10)
entry_name = tk.Entry(frame, width=15)
entry_math = tk.Entry(frame, width=10)
entry_eng = tk.Entry(frame, width=10)
entry_sci = tk.Entry(frame, width=10)

entry_id.grid(row=1, column=0)
entry_name.grid(row=1, column=1)
entry_math.grid(row=1, column=2)
entry_eng.grid(row=1, column=3)
entry_sci.grid(row=1, column=4)

tk.Button(frame, text="Add Student", command=add_student).grid(row=1, column=5, padx=10)

# Search
search_box = tk.Entry(root, width=20)
search_box.pack()
tk.Button(root, text="Search", command=search_student).pack(pady=5)

# Table
cols = ("ID", "Name", "Math", "English", "Science")
table = ttk.Treeview(root, columns=cols, show="headings")
for col in cols:
    table.heading(col, text=col)
table.pack()

# Stats button
tk.Button(root, text="Show Statistics", command=show_stats).pack(pady=5)

# Load existing data
load_data()

root.mainloop()
