import streamlit as st
import pandas as pd
import os
from urllib.parse import quote

# =====================================================
# KONFIGURASI HALAMAN
# =====================================================
st.set_page_config(
    page_title="Katalog Tas",
    layout="wide"
)

# =====================================================
# BANNER
# =====================================================
banner_path = "anggrekku.jpeg"

if os.path.exists(banner_path):
    st.image(banner_path, use_container_width=True)

# =====================================================
# JUDUL
# =====================================================
st.title("🌸 Koleksi Tas Berdasarkan Kategori")
st.divider()

# =====================================================
# LOAD DATA
# =====================================================
csv_path = "data_anggrek1.csv"

try:
    if os.path.exists(csv_path):

        # Membaca file CSV
        df = pd.read_csv(csv_path)

        # Menghapus data yang tidak memiliki foto
        df = df.dropna(subset=["foto"])

        # Ambil daftar kategori unik
        daftar_kategori = df["kategori"].unique()

        # =================================================
        # LOOP PER KATEGORI
        # =================================================
        for kategori in daftar_kategori:

            st.header(f"🌿 Tas Jenis {kategori.capitalize()}")

            data_per_kategori = df[df["kategori"] == kategori]

            # Membuat 4 kolom
            cols = st.columns(4)

            # Reset index agar looping rapi
            for index, row in data_per_kategori.reset_index(drop=True).iterrows():

                nama_foto = str(row["foto"]).strip()

                with cols[index % 4]:

                    if os.path.exists(nama_foto):

                        # Tampilkan gambar
                        st.image(nama_foto, use_container_width=True)

                        # Nama anggrek
                        st.subheader(row["nama"])

                        # Harga
                        st.markdown(
                            f"### 💰 Rp {row['harga']:,}"
                        )

                        # Status
                        st.markdown(
                            f"**Status:** {row['status']}"
                        )

                    else:
                        st.warning(
                            f"Foto '{nama_foto}' tidak ditemukan"
                        )

            st.divider()

    else:
        st.error("File 'data_anggrek1.csv' tidak ditemukan!")

except Exception as e:
    st.error(f"Terjadi kesalahan: {e}")

# =====================================================
# FOOTER / KONTAK
# =====================================================
st.write("")
st.write("")
st.divider()

st.subheader("📞 Hubungi Kami")

col1, col2 = st.columns(2)

# -----------------------------------------------------
# ALAMAT
# -----------------------------------------------------
with col1:
    st.markdown("""
    **Alamat Galeri:**  
    Jl. Anggrek Indah No. 123  
    Kecamatan Bunga, Kota Flora  
    Jawa Barat
    """)

# -----------------------------------------------------
# WHATSAPP
# -----------------------------------------------------
with col2:

    no_hp = "6287711595292"

    pesan_wa = (
        "Halo, saya tertarik memesan Tas "
        "di katalog Anda."
    )

    # Encode pesan WA
    pesan_encoded = quote(pesan_wa)

    link_wa = (
        f"https://wa.me/{no_hp}"
        f"?text={pesan_encoded}"
    )

    st.markdown("**WhatsApp:**")

    st.link_button(
        "📲 Pesan Sekarang via WhatsApp",
        link_wa
    )

# =====================================================
# COPYRIGHT
# =====================================================
st.caption(
    "© 2026 Toko Tas Digital - Semua Hak Dilindungi"
)