# Proyek Akhir Pekan 3 - Pembersih dan Perapih Data Transaksi

try:
    # 1. Membaca file transaksi_kotor.txt
    with open("transaksi_kotor.txt", "r", encoding="utf-8") as file_input:
        
        # 2. Menyiapkan file laporan_bersih.txt
        with open("laporan_bersih.txt", "w", encoding="utf-8") as file_output:
            
            # Menulis header laporan
            file_output.write("LAPORAN TRANSAKSI BERSIH\n")
            file_output.write("=========================\n")
            
            grand_total = 0  # Untuk menghitung total keseluruhan
            
            # 3. Memproses baris per baris
            for baris in file_input:
                
                # Cek baris kosong, jika kosong skip
                if baris.strip() == "":
                    continue
                
                # a. Bersihkan spasi di awal/akhir
                baris = baris.strip()
                
                # b. Pecah data jadi list
                data_potongan = baris.split(",")
                
                # Pastikan jumlah kolom sesuai
                if len(data_potongan) != 4:
                    continue
                
                # c. Proses setiap bagian
                id_bersih = data_potongan[0].strip().upper()
                nama_bersih = data_potongan[1].strip().title()
                jumlah_bersih = int(data_potongan[2].strip())
                harga_bersih = float(data_potongan[3].strip())
                
                # d. Hitung total harga
                total_harga = jumlah_bersih * harga_bersih
                grand_total += total_harga  # tambahkan ke grand total
                
                # e. Tulis ke file output
                string_output = (
                    f"ID: {id_bersih} | Produk: {nama_bersih} "
                    f"| Jumlah: {jumlah_bersih} | Total Harga: Rp {total_harga}"
                )
                file_output.write(string_output + "\n")
            
            # 4. Footer laporan
            file_output.write(f"--- ANALISIS SELESAI ---\n")
            file_output.write(f"Total Keseluruhan: Rp {grand_total}\n")

    # 5. Konfirmasi di terminal
    print("Proses pembersihan data selesai. Laporan disimpan di laporan_bersih.txt")

except FileNotFoundError:
    print("❌ File transaksi_kotor.txt tidak ditemukan. Pastikan file ada di folder yang sama.")
