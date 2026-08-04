import streamlit as st
import pandas as pd
import plotly.express as px

from crud import get_pegawai

st.title("📊 Dashboard")

data = get_pegawai()

if len(data) == 0:
    st.warning("Belum ada data pegawai.")
else:

    df = pd.DataFrame([dict(row) for row in data])

    st.subheader("Jumlah Pegawai")

    col1, col2 = st.columns(2)

    with col1:
        st.metric("Total Pegawai", len(df))

    with col2:
        st.metric("Rata-rata Umur", round(df["umur"].mean(), 1))

    st.divider()

    # =====================================
    # GRAFIK JENIS KELAMIN
    # =====================================

    st.subheader("Perbandingan Jenis Kelamin")

    jk = (
        df["jenis_kelamin"]
        .value_counts()
        .reset_index()
    )

    jk.columns = ["Jenis Kelamin", "Jumlah"]

    fig1 = px.bar(
        jk,
        x="Jenis Kelamin",
        y="Jumlah",
        text="Jumlah",
        color="Jenis Kelamin",
        color_discrete_map={
            "Laki-laki": "#3498db",
            "Perempuan": "#ff69b4",
        }
    )

    fig1.update_traces(
        textfont = dict(
            color="white"
        )
    )

    fig1.update_layout(
        xaxis_tickangle=0,
        height=400
    )

    st.plotly_chart(fig1, width="stretch")

    st.divider()

    # =====================================
    # GRAFIK PENDIDIKAN
    # =====================================

    st.subheader("Pendidikan Terakhir")

    pendidikan = (
        df["pendidikan"]
        .value_counts()
        .reindex(["SMA", "D3", "S1", "S2", "S3"], fill_value=0)
        .reset_index()
    )

    pendidikan.columns = ["Pendidikan", "Jumlah"]

    fig2 = px.bar(
        pendidikan,
        x="Pendidikan",
        y="Jumlah",
        text="Jumlah",
        color="Pendidikan",
        color_discrete_map={
            "SMA": "#e74c3c",
            "D3": "#f39c12",
            "S1": "#2ecc71",
            "S2": "#3498db",
            "S3": "#9b59b6"
    }
    )

    fig2.update_traces(
        textfont=dict(
            color="white"
        )
    )

    fig2.update_layout(
        xaxis_tickangle=0,
        height=400
    )

    st.plotly_chart(fig2, use_container_width=True)

    st.divider()

    # =====================================
    # GRAFIK USIA
    # =====================================

    st.subheader("Rentang Usia Pegawai")

    # Membuat kelompok usia
    bins = [18, 25, 30, 35, 40, 100]
    labels = [
        "18-25",
        "26-30",
        "31-35",
        "36-40",
        ">40"
    ]

    df["Rentang Usia"] = pd.cut(
        df["umur"],
        bins=bins,
        labels=labels,
        include_lowest=True
    )

    usia = (
        df["Rentang Usia"]
        .value_counts()
        .sort_index()
        .reset_index()
    )

    usia.columns = ["Rentang Usia", "Jumlah"]

    fig3 = px.bar(
        usia,
        x="Rentang Usia",
        y="Jumlah",
        text="Jumlah",
        color="Rentang Usia",
        color_discrete_sequence=px.colors.qualitative.Set2
    )

    fig3.update_traces(
        textfont=dict(
            color="white"
        )
    )

    fig3.update_layout(
        height=400,
        showlegend=False,
        xaxis_title="Rentang Usia",
        yaxis_title="Jumlah Pegawai"
    )

    st.plotly_chart(fig3, use_container_width=True)