import data
import kasir
import diskon
import utils
import laporan


utils.garis()
print("🛒 Selamat datang di", data.nama_toko)
print("Alamat :", data.alamat_toko)
print("Telp   :", data.telepon)
utils.garis()

daftar_barang = []
daftar_harga = []

while True:
    barang = input("Masukkan nama barang (atau 'selesai'): ")
    if barang.lower() == "selesai":
        break
    harga = utils.input_angka("Masukkan harga barang: ")
    daftar_barang.append(barang)
    daftar_harga.append(harga)

total = kasir.hitung_total(daftar_harga)
potongan = diskon.hitung_diskon(total)
bayar = total - potongan

kasir.cetak_struk(daftar_barang, daftar_harga, total, potongan, bayar)

laporan.simpan_laporan("laporan.txt", daftar_barang, daftar_harga, total, potongan, bayar)

print("\n✅ Data penjualan berhasil disimpan ke laporan.txt")
print("Terima kasih sudah belanja di", data.nama_toko)
