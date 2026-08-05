from database import connect_db


# CREATE
def tambah_pegawai(pegawai):
    conn = connect_db()

    conn.execute("""
        INSERT INTO pegawai
        (id_pegawai, nama, jenis_kelamin, umur, pendidikan, jabatan, alamat)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (
        pegawai.id_pegawai, 
        pegawai.nama,
        pegawai.jenis_kelamin,
        pegawai.umur,
        pegawai.pendidikan,
        pegawai.jabatan,
        pegawai.alamat
    ))

    conn.commit()
    conn.close()


# READ
def get_pegawai():
    conn = connect_db()

    cursor = conn.cursor()

    cursor.execute("""
        SELECT *
        FROM pegawai
        ORDER BY id ASC
    """)

    data = cursor.fetchall()
    conn.close()
    return data


# DELETE
def hapus_pegawai(id):
    conn = connect_db()
    cursor = conn.cursor()

    print("ID yang akan dihapus:", id)

    cursor.execute(
        "DELETE FROM pegawai WHERE id=?",
        (int(id),)
    ) 
    
    print("Row terhapus =", cursor.rowcount)

    conn.commit()
    conn.close()


# UPDATE
def update_pegawai(id, pegawai):
    print("ID =", id)

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE pegawai
        SET
            id_pegawai=?,
            nama=?,
            jenis_kelamin=?,
            umur=?,
            pendidikan=?,
            jabatan=?,
            alamat=?
        WHERE id=?
    """, (
        pegawai.id_pegawai, 
        pegawai.nama,
        pegawai.jenis_kelamin,
        pegawai.umur,
        pegawai.pendidikan,
        pegawai.jabatan,
        pegawai.alamat,
        int(id)
    ))

    print("Row diupdate =", cursor.rowcount)

    conn.commit()
    conn.close()