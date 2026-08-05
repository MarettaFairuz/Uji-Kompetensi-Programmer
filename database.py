import sqlite3

DATABASE = "pegawai.db"


def connect_db():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn


def create_table():
    conn = connect_db()

    conn.execute("""
    CREATE TABLE IF NOT EXISTS pegawai(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        id_pegawai TEXT NOT NULL, 
        nama TEXT NOT NULL,
        jenis_kelamin TEXT NOT NULL,
        umur INTEGER NOT NULL,
        pendidikan TEXT NOT NULL,
        jabatan TEXT NOT NULL,
        alamat TEXT NOT NULL
    )
    """)

    conn.commit()
    conn.close()