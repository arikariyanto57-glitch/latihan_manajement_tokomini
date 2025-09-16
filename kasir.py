def hitung_total(daftar_harga):
    total = 0
    for harga in daftar_harga:
        total += harga
    return total

def cetak_struk(daftar_barang, daftar_harga, total, potongan, bayar):
    print("\n===== STRUK BELANJA =====")
    for i in range(len(daftar_barang)):
        print(f"{i+1}. {daftar_barang[i]} - Rp{daftar_harga[i]}")
    print("-------------------------")
    print("Total Belanja : Rp", total)
    print("Diskon        : Rp", potongan)
    print("Total Bayar   : Rp", bayar)
    print("=========================")
