import streamlit as st

# 1. FUNGSI BUATAN SENDIRI (Memenuhi syarat fungsi & logika if/else)
def hitung_total_belanja(harga, jumlah, status_member, diskon_promo):
    subtotal = harga * jumlah
    
    # Logika if/else untuk menentukan diskon member & minimum belanja
    if status_member == "Member VIP":
        diskon_member = 10  # Tambahan diskon 10%
    elif status_member == "Member Reguler":
        diskon_member = 5   # Tambahan diskon 5%
    else:
        diskon_member = 0   # Non-member tidak dapat diskon member

    # Bonus diskon 5% jika subtotal di atas Rp 500.000
    if subtotal >= 500000:
        diskon_belanja = 5
    else:
        diskon_belanja = 0

    total_persen_diskon = diskon_promo + diskon_member + diskon_belanja
    
    # Batasi maksimal diskon agar tidak lebih dari 70%
    if total_persen_diskon > 70:
        total_persen_diskon = 70

    potongan_harga = subtotal * (total_persen_diskon / 100)
    total_akhir = subtotal - potongan_harga

    return subtotal, potongan_harga, total_akhir, total_persen_diskon


# Konfigurasi halaman
st.set_page_config(page_title="Kasir Sederhana", page_icon="🛒")
st.title("🛒 Aplikasi Kasir Sederhana dengan Diskon")
st.write("Aplikasi ini dibuat untuk memenuhi Tugas 1 menggunakan Python & Streamlit.")

# Dictionary daftar menu/produk dan harganya
daftar_produk = {
    "Kopi Arabika 250g": 85000,
    "Teh Matcha Premium": 65000,
    "Tumbler Stainless": 150000,
    "Paket Hampers Spesial": 300000,
    "Mesin Kopi Mini": 750000
}

st.divider()

# 2. EMPAT WIDGET INPUT
col1, col2 = st.columns(2)

with col1:
    # Widget Input 1: Selectbox
    produk_dipilih = st.selectbox("Pilih Produk:", list(daftar_produk.keys()))
    harga_satuan = daftar_produk[produk_dipilih]
    st.caption(f"Harga satuan: Rp {harga_satuan:,.0f}")

    # Widget Input 2: Number Input
    jumlah_beli = st.number_input("Jumlah Barang:", min_value=1, max_value=100, value=2, step=1)

with col2:
    # Widget Input 3: Radio Button
    status_member = st.radio(
        "Status Pelanggan:",
        ["Non-Member", "Member Reguler (+5%)", "Member VIP (+10%)"]
    )
    # Bersihkan teks label agar sesuai dengan kondisi di fungsi
    status_bersih = status_member.split(" (")[0]

    # Widget Input 4: Slider
    diskon_promo = st.slider("Diskon Promo Toko (%):", min_value=0, max_value=50, value=10, step=5)

# Proses perhitungan menggunakan fungsi buatan sendiri
subtotal, potongan, total_bayar, persen_total = hitung_total_belanja(
    harga_satuan, jumlah_beli, status_bersih, diskon_promo
)

st.divider()

# 3. OUTPUT ST.METRIC & GRAFIK
st.subheader("Rincian Pembayaran")

m1, m2, m3 = st.columns(3)

with m1:
    st.metric(label="Subtotal", value=f"Rp {subtotal:,.0f}")

with m2:
    st.metric(
        label=f"Total Diskon ({persen_total}%)",
        value=f"Rp {potongan:,.0f}",
        delta="Hemat",
        delta_color="normal"
    )

with m3:
    # Output utama st.metric
    st.metric(
        label="Total Bayar Akhir",
        value=f"Rp {total_bayar:,.0f}",
        delta=f"-Rp {potongan:,.0f}",
        delta_color="inverse"
    )

# Bonus Output Grafik Perbandingan Harga
#st.subheader("Grafik Perbandingan Harga")
#data_grafik = pd.DataFrame({
#    "Kategori": ["Harga Awal (Subtotal)", "Potongan Diskon", "Total Bayar"],
#    "Nominal (Rp)": [subtotal, potongan, total_bayar]
#})
#st.bar_chart(data_grafik.set_index("Kategori"))