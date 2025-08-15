# 1. Fungsi Tambahan (Bonus)
def get_numeric_input(prompt):
    while True:
        try:
            value = float(input(prompt))
            return value
        except ValueError:
            print("Input tidak valid. Masukkan angka yang benar.")

def format_rupiah(angka):
    return f"Rp {angka:,.2f}".replace(",", ".").replace(".", ",", 1)

# 2. Fungsi-fungsi utama
def tampilkan_header():
    print("=" * 43)
    print(" SELAMAT DATANG DI TOKO SERBAGUNA")
    print("=" * 43)

def hitung_subtotal(daftar_harga, daftar_jumlah):
    subtotal = 0
    for i in range(len(daftar_harga)):
        subtotal += daftar_harga[i] * daftar_jumlah[i]
    return subtotal

def hitung_diskon(subtotal):
    if subtotal >= 500_000:
        persen = 10
    elif subtotal >= 300_000:
        persen = 5
    else:
        persen = 0
    jumlah_diskon = subtotal * (persen / 100)
    return jumlah_diskon, persen

def tampilkan_struk(nama_barang, harga_barang, jumlah_barang, subtotal, total_diskon, persen_diskon):
    print("=" * 43)
    print(" STRUK PEMBELIAN ANDA")
    print("=" * 43)
    print("Detail Belanja:")

    for i in range(len(nama_barang)):
        total = harga_barang[i] * jumlah_barang[i]
        print(f"{i+1}. {nama_barang[i]} ({jumlah_barang[i]} x {format_rupiah(harga_barang[i])}) = {format_rupiah(total)}")

    print("-" * 43)
    print(f"Subtotal : {format_rupiah(subtotal)}")
    print(f"Diskon ({persen_diskon}%) : - {format_rupiah(total_diskon)}")
    print("-" * 43)
    print(f"Total yang harus dibayar: {format_rupiah(subtotal - total_diskon)}")
    print("=" * 43)
    print(" TERIMA KASIH TELAH BERBELANJA!")
    print("=" * 43)

# 3. Program Utama
# List penampung data
daftar_nama_barang = []
daftar_harga_barang = []
daftar_jumlah_barang = []

# Tampilkan header
tampilkan_header()
print("--- Masukkan Detail Barang ---")
print("(Ketik 'selesai' di nama barang untuk selesai)")

# Loop utama input barang
while True:
    nama = input("Nama Barang: ")
    if nama.lower() == "selesai":
        break

    harga = get_numeric_input("Harga Satuan: Rp ")
    jumlah = get_numeric_input("Jumlah: ")

    daftar_nama_barang.append(nama)
    daftar_harga_barang.append(harga)
    daftar_jumlah_barang.append(jumlah)

    print("--- Barang berhasil ditambahkan! ---")

# Hitung subtotal
print("Menghitung total belanja Anda...")
subtotal = hitung_subtotal(daftar_harga_barang, daftar_jumlah_barang)

# Hitung diskon
total_diskon, persen_diskon = hitung_diskon(subtotal)

# Tampilkan struk
tampilkan_struk(daftar_nama_barang, daftar_harga_barang, daftar_jumlah_barang,
                subtotal, total_diskon, persen_diskon)
