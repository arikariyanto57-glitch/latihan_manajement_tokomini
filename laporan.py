def simpan_laporan(nama_file, daftar_barang, daftar_harga, total, potongan, bayar):
    with open(nama_file, "a") as f:
        f.write("===== LAPORAN PENJUALAN =====\n")
        for i in range(len(daftar_barang)):
            f.write(f"{i+1}. {daftar_barang[i]} - {daftar_harga[i]}\n")
        f.write("-----------------------------\n")
        f.write(f"Total Belanja : {total}\n")
        f.write(f"Diskon        : {potongan}\n")
        f.write(f"Total Bayar   : {bayar}\n\n")
