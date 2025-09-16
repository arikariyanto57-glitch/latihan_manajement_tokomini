def garis():
    print("="*50)

def format_rupiah(angka):
    return f"Rp{angka:,}".replace(",", ".")

def input_angka(pesan):
    while True:
        try:
            nilai = int(input(pesan))
            return nilai
        except pesan:
            print("⚠️ Input harus berupa angka!")
