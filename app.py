import streamlit as st
import re
from collections import Counter

# Konfigurasi halaman
st.set_page_config(page_title="4D Pattern Analyzer", layout="centered")

def classify(digit):
    d = int(digit)
    if d in [0, 2, 4]: return "024" # Genap Kecil
    if d in [6, 8]:    return "68"  # Genap Besar
    if d in [1, 3]:    return "13"  # Ganjil Kecil
    if d in [5, 7, 9]: return "579" # Ganjil Besar
    return ""

st.title("🎯 4D Pattern Analyzer")
st.write("Klasifikasi: 024 (GK), 68 (GB), 13 (JK), 579 (JB)")

# Input teks area untuk banyak angka
raw_input = st.text_area("Masukkan Angka 4D:", placeholder="Contoh: 4617, 1234*5567 8890", height=150)

if st.button("Generate 10 Prediksi"):
    # Membersihkan input menggunakan regex (hanya ambil angka 4 digit)
    clean_data = re.findall(r'\b\d{4}\b', raw_input)
    
    if not clean_data:
        st.error("Masukkan minimal satu set angka 4 digit yang valid!")
    else:
        # 1. Konversi ke Pola
        list_pola = []
        for num in clean_data:
            p = ",".join([classify(d) for d in num])
            list_pola.append(p)
        
        st.subheader("History Pola Terdeteksi")
        st.code(" | ".join(list_pola))

        # 2. Logika Prediksi (Berdasarkan Frekuensi)
        counts = Counter(list_pola)
        sorted_pola = [item for item, count in counts.most_common()]
        
        st.subheader("🔥 10 Prediksi Pola Berikutnya")
        default_patterns = ["024,68,13,579", "579,13,68,024", "13,024,579,68", "68,579,024,13"]
        
        for i in range(10):
            # Ambil dari data populer, jika habis ambil dari default
            p_text = sorted_pola[i % len(sorted_pola)] if sorted_pola else default_patterns[i % len(default_patterns)]
            st.success(f"**Prediksi #{i+1}:** {p_text}")
