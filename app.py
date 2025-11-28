import tkinter as tk
from tkinter import ttk, messagebox
from tkcalendar import DateEntry
from datetime import date
import sqlite3
import os

root = tk.Tk()
root.title("Presensi Guru")
root.geometry("1000x600")

DB_NAME = "absensi.db"
DB_PATH = os.path.join(os.getcwd(), DB_NAME)

def get_db_connection():
    return sqlite3.connect(DB_PATH)

def open_login():
    win = tk.Toplevel(root)
    win.title("Login Admin")
    win.geometry("300x200")

    tk.Label(win, text="Username:").pack(pady=5)
    entry_user = tk.Entry(win)
    entry_user.pack()

    tk.Label(win, text="Password:").pack(pady=5)
    entry_pass = tk.Entry(win, show="*")
    entry_pass.pack()


header = tk.Frame(root)
header.pack(fill="x", padx=10, pady=10)

tk.Label(header, text="Tanggal:").pack(side="left")

tanggal_var = tk.StringVar()
tanggal_pick = DateEntry(header, width=12, date_pattern="yyyy-mm-dd", textvariable=tanggal_var)
tanggal_pick.set_date(date.today())
tanggal_pick.pack(side="left", padx=5)

tk.Button(header, text="Login Admin", width=12, command=open_login).pack(side="right")

content = tk.Frame(root)
content.pack(fill="both", expand=True)

content.columnconfigure(0, weight=1)
content.columnconfigure(1, weight=1)
content.rowconfigure(0, weight=1)

frame1 = tk.Frame(content, bd=2, relief="solid")
frame1.grid(row=0, column=0, sticky="nsew", padx=5, pady=5)

tk.Label(frame1, text="Jam Awal", font=("Arial", 12, "bold")).grid(row=0, column=0, pady=5)

row_awal = tk.Frame(frame1)
row_awal.grid(row=1, column=0, pady=5)

tk.Label(row_awal, text="ID Guru: ").pack(side="left")
entry_id_awal = tk.Entry(row_awal, width=15)
entry_id_awal.pack(side="left", padx=5)

columns = ("id", "nama", "mapel", "kelas", "hadir")
table_awal = ttk.Treeview(frame1, columns=columns, show="headings")

for col in columns:
    table_awal.heading(col, text=col.upper())
    table_awal.column(col, width=140, anchor="center")  

table_awal.grid(row=2, column=0, sticky="nsew", padx=5, pady=5)

frame1.rowconfigure(2, weight=1)
frame1.columnconfigure(0, weight=1)

frame2 = tk.Frame(content, bd=2, relief="solid")
frame2.grid(row=0, column=1, sticky="nsew", padx=5, pady=5)

tk.Label(frame2, text="Jam Akhir", font=("Arial", 12, "bold")).grid(row=0, column=0, pady=5)

row_akhir = tk.Frame(frame2)
row_akhir.grid(row=1, column=0, pady=5)

tk.Label(row_akhir, text="ID Guru: ").pack(side="left")
entry_id_akhir = tk.Entry(row_akhir, width=15)
entry_id_akhir.pack(side="left", padx=5)

table_akhir = ttk.Treeview(frame2, columns=columns, show="headings")

for col in columns:
    table_akhir.heading(col, text=col.upper())
    table_akhir.column(col, width=140, anchor="center")

table_akhir.grid(row=2, column=0, sticky="nsew", padx=5, pady=5)

frame2.rowconfigure(2, weight=1)
frame2.columnconfigure(0, weight=1)

root.mainloop()
