import streamlit as st
import pandas as pd

from crud import (
    tambah_pegawai,
    get_pegawai,
    hapus_pegawai,
    update_pegawai
)

from models import Pegawai

st.title("👨‍💼 Data Pegawai")

if "success" in st.session_state:
    st.success(st.session_state["success"])
    del st.session_state["success"]

tab1, tab2 = st.tabs(["➕ Tambah Pegawai", "📋 Data Pegawai"])


# ======================================================
# TAB TAMBAH
# ======================================================

with tab1:

    st.subheader("Form Tambah Pegawai")

    with st.form("form_tambah"):
        id_pegawai = st.text_input("ID Pgegawai")

        nama = st.text_input("Nama")

        jenis_kelamin = st.selectbox(
            "Jenis Kelamin",
            [
                "Laki-laki",
                "Perempuan"
            ]
        )

        umur = st.number_input(
            "Umur",
            min_value=18,
            max_value=70,
            value=18
        )

        pendidikan = st.selectbox(
            "Pendidikan",
            [
                "SMA",
                "D3",
                "S1",
                "S2",
                "S3"
            ]
        )

        jabatan = st.text_input("Jabatan")

        alamat = st.text_area("Alamat")

        simpan = st.form_submit_button("💾 Simpan")

        if simpan:

            if nama == "" or jabatan == "" or alamat == "":

                st.warning("Semua data harus diisi.")

            else:

                pegawai = Pegawai(
                    id_pegawai, 
                    nama,
                    jenis_kelamin,
                    umur,
                    pendidikan,
                    jabatan,
                    alamat
                )

                tambah_pegawai(pegawai)

                st.session_state["success"] = ("Data pegawai berhasil ditambahkan.")


# ======================================================
# TAB DATA
# ======================================================

with tab2:

    st.subheader("Daftar Pegawai")

    data = get_pegawai()

    df = pd.DataFrame([dict(row) for row in data])

    if len(data) == 0:

        st.info("Belum ada data.")

    else:
        df = pd.DataFrame([dict(row) for row in data])
        df = df.sort_values("id").reset_index(drop=True)

        # Simpan id untuk proses edit/hapus
        df_tampil = df.copy()

        df_tampil = df_tampil.drop(columns=["id"])

        df_tampil.insert(0,"No", range(1, len(df_tampil) + 1))

        df_tampil = df_tampil.rename(columns={
            "id_pegawai" : "ID Pegawai",
            "nama": "Nama",
            "jenis_kelamin": "Jenis Kelamin",
            "umur": "Umur",
            "pendidikan": "Pendidikan",
            "jabatan": "Jabatan",
            "alamat": "Alamat"
        })
        
        st.dataframe(
            df_tampil,
            width="stretch",
            hide_index=True
        )

        st.divider()
        st.subheader("Edit dan Update Pegawai")

        nama_update = st.selectbox(
        "Pilih Pegawai",
        df["nama"], 
        key="update"
        )

        pegawai_update = df[df["nama"] == nama_update].iloc[0]

        with st.form("form_edit"):
            edit_id_pegawai = st.text_input(
                "ID Pegawai", 
                value=pegawai_update["id_pegawai"]
            )

            edit_nama = st.text_input(
                "Nama",
                value=pegawai_update["nama"]
            )

            edit_jk = st.selectbox(
                "Jenis Kelamin",
                [
                    "Laki-laki",
                    "Perempuan"
                ],
                index=0 if pegawai_update["jenis_kelamin"] == "Laki-laki" else 1
            )

            edit_umur = st.number_input(
                "Umur",
                min_value=18,
                max_value=70,
                value=int(pegawai_update["umur"])
            )

            daftar_pendidikan = [
                "SMA",
                "D3",
                "S1",
                "S2",
                "S3"
            ]

            edit_pendidikan = st.selectbox(
                "Pendidikan",
                daftar_pendidikan,
                index=daftar_pendidikan.index(
                    pegawai_update["pendidikan"]
                )
            )

            edit_jabatan = st.text_input(
                "Jabatan",
                value=pegawai_update["jabatan"]
            )

            edit_alamat = st.text_area(
                "Alamat",
                value=pegawai_update["alamat"]
            )

            if st.form_submit_button("💾 Update"):

                data_baru = Pegawai(
                    edit_id_pegawai, 
                    edit_nama,
                    edit_jk,
                    edit_umur,
                    edit_pendidikan,
                    edit_jabatan,
                    edit_alamat
                )

                update_pegawai(
                    pegawai_update["id"],
                    data_baru
                )

                st.session_state["success"] = "Data pegawai berhasil diupdate"
                st.rerun()

        st.divider()
        st.subheader("🗑 Hapus Pegawai")

        nama_hapus = st.selectbox(
            "Pilih Pegawai yang akan dihapus",
                df["nama"],
                key="hapus"
                 )

        pegawai_hapus = df[df["nama"] == nama_hapus].iloc[0]

        yakin = st.checkbox("Saya yakin ingin menghapus data ini")

        if yakin:
            if st.button("🗑 Hapus Data"):

                hapus_pegawai(pegawai_hapus["id"])

                st.session_state["success"] = "Data pegawai berhasil dihapus."

                st.rerun()