import streamlit as st
from database import create_table

create_table()

st.set_page_config(
    page_title="Manajemen Data Pegawai",
    page_icon="👨‍💼",
    layout="wide"
)

home = st.Page(
    "Home.py",
    title="Home",
    default=True
)

dashboard = st.Page(
    "pages/Dashboard.py",
    title="Dashboard"
)

pegawai = st.Page(
    "pages/Data_Pegawai.py",
    title="Data Pegawai"
)

pg = st.navigation([
    home,
    dashboard,
    pegawai
])

pg.run()