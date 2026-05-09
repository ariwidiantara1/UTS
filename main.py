import sqlite3
from tkinter import *
from tkinter import messagebox

# Database setup
conn = sqlite3.connect('students.db')
cursor = conn.cursor()

cursor.execute('''
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    nim TEXT,
    score INTEGER
)
''')
conn.commit()

# Functions
def add_student():
    name = entry_name.get()
    nim = entry_nim.get()
    score = entry_score.get()

    if name == "" or nim == "" or score == "":
        messagebox.showwarning("Warning", "Semua field harus diisi!")
        return

    cursor.execute("INSERT INTO students (name, nim, score) VALUES (?, ?, ?)", (name, nim, score))
    conn.commit()
    messagebox.showinfo("Sukses", "Data berhasil ditambahkan!")
    clear_fields()
    show_data()

def show_data():
    listbox.delete(0, END)
    cursor.execute("SELECT * FROM students")
    rows = cursor.fetchall()
    for row in rows:
        listbox.insert(END, row)

def clear_fields():
    entry_name.delete(0, END)
    entry_nim.delete(0, END)
    entry_score.delete(0, END)

# UI
root = Tk()
root.title("Aplikasi Data Siswa - SQLite")
root.geometry("500x400")

Label(root, text="Nama").pack()
entry_name = Entry(root)
entry_name.pack()

Label(root, text="NIM").pack()
entry_nim = Entry(root)
entry_nim.pack()

Label(root, text="Nilai").pack()
entry_score = Entry(root)
entry_score.pack()

Button(root, text="Tambah Data", command=add_student).pack(pady=10)
Button(root, text="Tampilkan Data", command=show_data).pack()

listbox = Listbox(root, width=70)
listbox.pack(pady=10)

show_data()

root.mainloop()
