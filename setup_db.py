import sqlite3
import os

DB_NAME = "absensi.db"
db_path = os.path.join(os.path.dirname(__file__), DB_NAME)

def init_db():
    conn = sqlite3.connect(db_path)
    c = conn.cursor()

    # tabel guru
    c.execute("""
    CREATE TABLE IF NOT EXISTS guru (
        id_guru TEXT PRIMARY KEY,
        nama TEXT NOT NULL,
        mapel TEXT
    )
    """)

    # tabel jadwal_harian (kosong dulu)
    c.execute("""
    CREATE TABLE IF NOT EXISTS jadwal_harian (
        id_jadwal INTEGER PRIMARY KEY AUTOINCREMENT,
        id_guru TEXT,
        tanggal TEXT,
        mapel TEXT,
        kelas TEXT,
        jam_awal INTEGER,
        jam_akhir INTEGER,
        FOREIGN KEY (id_guru) REFERENCES guru(id_guru)
    )
    """)

    # tabel presensi (kosong)
    c.execute("""
    CREATE TABLE IF NOT EXISTS presensi (
        id_presensi INTEGER PRIMARY KEY AUTOINCREMENT,
        id_jadwal INTEGER,
        hadir_awal INTEGER DEFAULT 0,
        hadir_akhir INTEGER DEFAULT 0,
        FOREIGN KEY (id_jadwal) REFERENCES jadwal_harian(id_jadwal)
    )
    """)

    conn.commit()
    conn.close()
    print("Database initialized at:", db_path)

if __name__ == "__main__":
    init_db()
