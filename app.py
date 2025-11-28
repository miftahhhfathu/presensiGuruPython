import tkinter as tk
from tkinter import ttk
from tkcalendar import DateEntry
from datetime import date

root = tk.Tk()
root.title("Presensi Guru")
root.geometry("1000x600")

header = tk.Frame(root)
header.pack(fill="x", padx=10, pady=10)

tk.Label(header, text="Tanggal:", font=("Arial", 11)).pack(side="left")

tanggal_var = tk.StringVar()
tanggal_pick = DateEntry(
    header,
    width=12,
    date_pattern="yyyy-mm-dd",
    textvariable=tanggal_var
)
tanggal_pick.set_date(date.today())
tanggal_pick.pack(side="left", padx=5)

def open_login():
    win = tk.Toplevel(root)
    win.title("Login Admin")
    win.geometry("320x200")
    win.resizable(False, False)

    frm = tk.Frame(win, padx=10, pady=10)
    frm.pack(fill="both", expand=True)

    tk.Label(frm, text="Username:").grid(row=0, column=0, sticky="w")
    entry_user = tk.Entry(frm, width=25)
    entry_user.grid(row=0, column=1, pady=6)

    tk.Label(frm, text="Password:").grid(row=1, column=0, sticky="w")
    entry_pass = tk.Entry(frm, show="*", width=25)
    entry_pass.grid(row=1, column=1, pady=6)

    tk.Label(frm, text="(UI only) Masuk hanya membuka menu admin").grid(row=2, column=0, columnspan=2, pady=(6,0))

    def on_login_click():
        # untuk frontend-only, langsung buka menu admin
        win.destroy()
        open_admin_menu()

    tk.Button(frm, text="Login", width=12, command=on_login_click).grid(row=3, column=0, columnspan=2, pady=10)

def open_admin_menu():
    win = tk.Toplevel(root)
    win.title("Menu Admin")
    win.geometry("320x260")
    win.resizable(False, False)

    frm = tk.Frame(win, padx=12, pady=12)
    frm.pack(fill="both", expand=True)

    tk.Label(frm, text="Menu Admin", font=("Arial", 14, "bold")).pack(pady=(0,8))

    tk.Button(frm, text="Kelola Data Guru", width=28, command=kelola_guru).pack(pady=6)
    tk.Button(frm, text="Kelola Jadwal", width=28).pack(pady=6)       # nanti tambahin command
    tk.Button(frm, text="Kelola Presensi", width=28).pack(pady=6)    # nanti tambahin command
    tk.Button(frm, text="Tutup", width=28, command=win.destroy).pack(pady=10)


content = tk.Frame(root)
content.pack(fill="both", expand=True)

content.columnconfigure(0, weight=1)
content.columnconfigure(1, weight=1)
content.rowconfigure(0, weight=1)

frame_awal = tk.Frame(content, bd=2, relief="solid")
frame_awal.grid(row=0, column=0, sticky="nsew", padx=5, pady=5)

tk.Label(frame_awal, text="Jam Awal", font=("Arial", 13, "bold")).grid(row=0, column=0, pady=8)

id_frame_awal = tk.Frame(frame_awal)
id_frame_awal.grid(row=1, column=0, pady=5)

tk.Label(id_frame_awal, text="ID Guru: ").pack(side="left")
entry_id_awal = tk.Entry(id_frame_awal, width=18)
entry_id_awal.pack(side="left", padx=5)

columns = ("id", "nama", "mapel", "kelas", "hadir")

table_awal = ttk.Treeview(frame_awal, columns=columns, show="headings", height=12)

for col in columns:
    table_awal.heading(col, text=col.upper())
    table_awal.column(col, width=130, anchor="center")

table_awal.grid(row=2, column=0, sticky="nsew", padx=5, pady=5)

frame_awal.rowconfigure(2, weight=1)
frame_awal.columnconfigure(0, weight=1)

frame_akhir = tk.Frame(content, bd=2, relief="solid")
frame_akhir.grid(row=0, column=1, sticky="nsew", padx=5, pady=5)

tk.Label(frame_akhir, text="Jam Akhir", font=("Arial", 13, "bold")).grid(row=0, column=0, pady=8)

id_frame_akhir = tk.Frame(frame_akhir)
id_frame_akhir.grid(row=1, column=0, pady=5)

tk.Label(id_frame_akhir, text="ID Guru: ").pack(side="left")
entry_id_akhir = tk.Entry(id_frame_akhir, width=18)
entry_id_akhir.pack(side="left", padx=5)

table_akhir = ttk.Treeview(frame_akhir, columns=columns, show="headings", height=12)

for col in columns:
    table_akhir.heading(col, text=col.upper())
    table_akhir.column(col, width=130, anchor="center")

table_akhir.grid(row=2, column=0, sticky="nsew", padx=5, pady=5)

frame_akhir.rowconfigure(2, weight=1)
frame_akhir.columnconfigure(0, weight=1)

root.mainloop()
