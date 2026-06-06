import streamlit as st

st.set_page_config(
    page_title="Ozon Analytics",
    layout="wide"
)

st.title("Ozon Analytics")

ozon_file = st.file_uploader(
    "Отчет Ozon",
    type=["xlsx"]
)

cost_file = st.file_uploader(
    "Файл себестоимости",
    type=["xlsx"]
)

if ozon_file and cost_file:
    st.success("Файлы загружены")