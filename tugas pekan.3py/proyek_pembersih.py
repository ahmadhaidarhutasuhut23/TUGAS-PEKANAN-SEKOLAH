try:
    # 1. Baca file transaksi_kotor.txt
    with open("transaksi_kotor.txt", "r", encoding="utf-8") as file_input:
        
        # 2. Siapkan file output laporan_bersih.txt
        with open("laporan_bersih.txt", "w", encoding="utf-8") as file_output:
            
            # Header laporan
            file_output.write("LAPORAN TRANSAKSI BERSIH\n")
            file_output.write("=========================\n")
            
            grand_total = 0  # Menyimpan total semua transaksi
            
            # 3. Loop membaca setiap baris dari file input
            for baris in file_input:
                
                # Lewati baris kosong
                if baris.strip() == "":
                    continue
                
                # Bersihkan spasi di awal & akhir
                baris = baris.strip()
                
                # Pecah jadi list berdasarkan koma
                data_potongan = baris.split(",")
                
                # Pastikan format benar (4 kolom)
                if len(data_potongan) != 4:
                    continue
                
                # Bersihkan & format setiap kolom
                id_bersih = data_potongan[0].strip().upper()
                nama_bersih = data_potongan[1].strip().title()
                jumlah_bersih = int(data_potongan[2].strip())
                harga_bersih = float(data_potongan[3].strip())
                
                # Hitung total harga
                total_harga = jumlah_bersih * harga_bersih
                grand_total += total_harga
                
                # Tulis data ke file output
                file_output.write(
                    f"ID: {id_bersih} | Produk: {nama_bersih} | Jumlah: {jumlah_bersih} | Total Harga: Rp {total_harga}\n"
                )
            
            # Footer laporan
            file_output.write(f"--- ANALISIS SELESAI ---\n")
            file_output.write(f"Total Keseluruhan: Rp {grand_total}\n")

    # Pesan sukses
    print("✅ Proses pembersihan data selesai. Laporan disimpan di laporan_bersih.txt")

except FileNotFoundError:
    print("❌ File transaksi_kotor.txt tidak ditemukan. Pastikan file ada di folder yang sama.")
