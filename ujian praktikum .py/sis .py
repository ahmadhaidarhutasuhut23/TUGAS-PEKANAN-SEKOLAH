"""
Sistem Informasi Siswa (SIS) Sederhana
Ujian Praktikum
"""

FILENAME = "database_siswa.txt"  
# Nama file tempat data siswa disimpan. File ini dipakai untuk "database".
# Jadi setiap data yang kita input tidak hilang meskipun program ditutup.

# -------------------- HELPER FUNCTIONS --------------------

def tentukan_grade(rata):
    # Fungsi untuk menentukan grade (A-E) berdasarkan nilai rata-rata
    if rata >= 85: return "A"       # Jika rata-rata >= 85, grade A
    elif rata >= 75: return "B"     # Jika 75 - 84, grade B
    elif rata >= 65: return "C"     # Jika 65 - 74, grade C
    elif rata >= 55: return "D"     # Jika 55 - 64, grade D
    else: return "E"                # Jika < 55, grade E

def hitung_statistik(nilai_list):
    """Mengembalikan tuple: (rata, nilai_max, nilai_min, grade)"""
    if not nilai_list:
        # Jika siswa belum punya nilai sama sekali
        return (0.0, 0, 0, tentukan_grade(0))
    # Hitung rata-rata
    rata = sum(nilai_list)/len(nilai_list)
    # Cari nilai tertinggi, terendah, lalu tentukan grade
    return (rata, max(nilai_list), min(nilai_list), tentukan_grade(rata))

def load_data():
    """Membaca file database_siswa.txt"""    
    data = {}
    try:
        with open(FILENAME, "r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()          # Hilangkan spasi/enter di awal akhir
                if not line: continue        # Lewati baris kosong
                # Format data di file: nis,nama,nilai1;nilai2;nilai3
                nis, nama, *nilai_str = line.split(",", 2)
                nilai_list = []
                if nilai_str:
                    # Pisahkan nilai yang dipisah tanda ";"
                    nilai_items = nilai_str[0].split(";") if nilai_str[0] else []
                    for n in nilai_items:
                        if n.strip().isdigit():    # Pastikan angka valid
                            nilai_list.append(int(n))
                data[nis] = {"nama": nama, "nilai": nilai_list}
    except FileNotFoundError:
        # Jika file belum ada, data kosong
        pass
    return data

def save_data(data):
    """Menyimpan kembali ke database_siswa.txt"""
    with open(FILENAME, "w", encoding="utf-8") as f:
        for nis, info in data.items():
            # Gabungkan semua nilai siswa jadi string dengan separator ";"
            nilai_str = ";".join(str(n) for n in info["nilai"])
            # Simpan ke file dengan format: nis,nama,nilai1;nilai2
            f.write(f"{nis},{info['nama']},{nilai_str}\n")

# -------------------- FITUR MENU --------------------

def lihat_daftar_siswa(data):
    # Menampilkan daftar semua siswa (hanya NIS dan nama)
    if not data:
        print("Belum ada data siswa.")
        return
    print("\nDaftar Siswa:")
    for nis, info in data.items():
        print(f"- {nis}: {info['nama']}")  # Format: 12345: Budi

def lihat_detail_siswa(data):
    # Melihat detail lengkap siswa berdasarkan NIS
    nis = input("Masukkan NIS: ").strip()
    if nis not in data:
        print("NIS tidak ditemukan.")
        return
    info = data[nis]
    # Hitung statistik nilai siswa
    rata, nmax, nmin, grade = hitung_statistik(info["nilai"])
    print(f"\nNIS: {nis}")
    print(f"Nama: {info['nama']}")
    print(f"Nilai: {info['nilai'] if info['nilai'] else 'Belum ada nilai'}")
    print(f"Rata-rata: {rata:.2f}")
    print(f"Nilai Tertinggi: {nmax}")
    print(f"Nilai Terendah: {nmin}")
    print(f"Grade: {grade}")

def tambah_siswa_baru(data):
    # Menambahkan siswa baru
    nis = input("Masukkan NIS baru: ").strip()
    if nis in data:
        print("NIS sudah ada!")    # NIS tidak boleh duplikat
        return
    nama = input("Masukkan Nama Lengkap: ").strip()
    data[nis] = {"nama": nama, "nilai": []}
    print("Siswa berhasil ditambahkan.")

def tambah_nilai_siswa(data):
    # Menambahkan nilai ke siswa berdasarkan NIS
    nis = input("Masukkan NIS: ").strip()
    if nis not in data:
        print("NIS tidak ditemukan.")
        return
    try:
        nilai = int(input("Masukkan nilai (0-100): "))
        if 0 <= nilai <= 100:
            data[nis]["nilai"].append(nilai)
            print("Nilai berhasil ditambahkan.")
        else:
            print("Nilai harus antara 0-100.")
    except ValueError:
        print("Input harus berupa angka.")

# -------------------- MAIN PROGRAM --------------------

def menu_utama():
    data = load_data()   # Ambil data siswa dari file
    while True:
        print("\n--- Sistem Informasi Siswa ---")
        print("1. Lihat Daftar Siswa")
        print("2. Lihat Detail Siswa")
        print("3. Tambah Siswa Baru")
        print("4. Tambah Nilai Siswa")
        print("5. Simpan & Keluar")
        pilihan = input("Pilih menu: ").strip()

        if pilihan == "1": lihat_daftar_siswa(data)
        elif pilihan == "2": lihat_detail_siswa(data)
        elif pilihan == "3": tambah_siswa_baru(data)
        elif pilihan == "4": tambah_nilai_siswa(data)
        elif pilihan == "5":
            save_data(data)   # Simpan data sebelum keluar
            print("Data berhasil disimpan. Program berakhir.")
            break
        else:
            print("Pilihan tidak valid!")   # Jika input selain 1-5

if __name__ == "__main__":
    menu_utama()  
    # Program akan berjalan dari sini. Pertama memanggil menu_utama().
    # Lalu user bisa pilih menu sesuai kebutuhan.
