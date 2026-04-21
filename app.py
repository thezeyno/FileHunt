import streamlit as st
import pandas as pd
from src.indexer import create_index
from src.searcher import load_index, search_files
from src.utils import format_size
from datetime import datetime

st.set_page_config(page_title="FileHunt", layout="wide")

st.title("🔍 FileHunt - Smart File Search Engine")

#Klasor yolu
folder_path = st.text_input("Klasör yolunu gir:")

#Index olusturma
if st.button("📂 Index Oluştur"):
    if folder_path:
        count = create_index(folder_path)
        st.success(f"{count} dosya indexlendi!")
    else:
        st.warning("Lütfen klasör yolu girin.")

#Index yukle
data = load_index()

if data:
    st.info(f"Toplam indexlenmiş dosya: {len(data)}")

    #Arama kutusu
    query = st.text_input("🔍 Arama yap")

    #Dosya turu filtresi
    file_type = st.selectbox(
        "Dosya türüne göre filtrele",
        ["Hepsi", ".txt", ".pdf", ".jpg", ".png", ".docx", ".xlsx"]
    )

    #Siralama
    sort_option = st.selectbox(
        "Sonuçları sırala",
        ["Yok", "Boyut", "Tarih"]
    )

    #Arama sonucu
    results = search_files(query, data)

    #Dosya turu filtresi uygula
    if file_type != "Hepsi":
        results = [r for r in results if r["name"].lower().endswith(file_type)]

    #Siralama uygula
    if sort_option == "Boyut":
        results = sorted(results, key=lambda x: x["size"], reverse=True)

    elif sort_option == "Tarih":
        results = sorted(
         results,
         key=lambda x: datetime.strptime(x["modified"], "%Y-%m-%d %H:%M:%S"),
         reverse=True
    )

    #Sonuclari goster
    if results:
        df = pd.DataFrame(results)
        df["size"] = df["size"].apply(format_size)
        st.dataframe(df)
    else:
        st.warning("Sonuç bulunamadı.")