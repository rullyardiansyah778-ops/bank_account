class RekeningBank():
    def __init__(self, nomor_rekening, nama_pemilik, saldo):
        self.nomor_rekening = nomor_rekening
        self.nama_pemilik = nama_pemilik
        self.saldo = saldo

    def tampilkan_info(self):
        print(f"Nomor Rekening : {self.nomor_rekening}")
        print(f"Nama Pemilik : {self.nama_pemilik}")
        print(f"Saldo : {self.saldo}")

daftar_rekening = []
rate_interest = 0.5

def buka_rekening():
    print("\n=== Buka Rekening Tabungan ===")
    nomor_rekening = input("Masukkan Nomor Rekening :")
    nama_pemilik = input("Nama Pemilik : ")
    saldo = input("Masukan Saldo Awal : ")
    saldo = float(saldo) + (float(rate_interest) * float(saldo))
    rek=RekeningBank(nomor_rekening, nama_pemilik, saldo)
    daftar=daftar_rekening.append(rek)

def setor():
    print("\n=== Setor Tabungan ===")
    cari_norek = input("Masukkan Nomor Rekening : ")
    for set_rek in daftar_rekening:
        if set_rek.nomor_rekening == cari_norek:
            print(f"Nomor Rekening : {set_rek.nomor_rekening}")
            print(f"Nama Pemilik : {set_rek.nama_pemilik}")
            print(f"Saldo Awal : {set_rek.saldo}")
            print("=" * 30)
            jml_setor = input("Jumlah Setor : ")
            saldo_akhir = float(set_rek.saldo) + (float(rate_interest) * float(set_rek.saldo))
            set_rek.saldo = float(saldo_akhir) + float(jml_setor)
            print("Saldo Akhir : ", set_rek.saldo)
            break

def tarik():
    print("\n=== Tarik Tabungan ===")
    cari_norek = input("Masukkan Nomor Rekening : ")
    for set_rek in daftar_rekening:
        if set_rek.nomor_rekening == cari_norek:
            print(f"Nomor Rekening : {set_rek.nomor_rekening}")
            print(f"Nama Pemilik : {set_rek.nama_pemilik}")
            print(f"Saldo Awal : {set_rek.saldo}")
            print("=" * 30)
            jml_tarik = input("Jumlah Penarikan : ")
            set_rek.saldo = float(set_rek.saldo) - float(jml_tarik)
            print("Saldo Akhir : ", set_rek.saldo)
            break
    
def cek_saldo():
    print("\n=== Saldo Tabungan ===")
    cari_norek = input("Masukkan Nomor Rekening : ")
    for set_rek in daftar_rekening:
        if set_rek.nomor_rekening == cari_norek:
            print(f"Nomor Rekening : {set_rek.nomor_rekening}")
            print(f"Nama Pemilik : {set_rek.nama_pemilik}")
            print(f"Saldo : {set_rek.saldo}")
            print("=" * 30)
            break

def lihat_data():
    print("\n=== Daftar Rekening ===")
    if not daftar_rekening:
        print("Data masih kosong")
    else:
        for i, tab in enumerate(daftar_rekening, start=1):
            print(f"\nData ke {i}")
            tab.tampilkan_info()

def tampilkan_menu():
    print("\n=== Menu Data Rekening ===")
    print("1. Buka Rekening")
    print("2. Setor Tabungan")
    print("3. Tarik Tabungan")
    print("4. Cek Saldo")
    print("5. Lihat Semua Rekening")
    print("6. Keluar")

while True:
    tampilkan_menu()
    pilihan = input("Pilih menu (1 - 6):")

    if pilihan == "1":
        buka_rekening()
    elif pilihan == "2":
        setor()
    elif pilihan == "3":
        tarik()
    elif pilihan == "4":
        cek_saldo()
    elif pilihan == "5":
        lihat_data()
    elif pilihan == "6":
        print("Program Selesai")
        break
    else:
        print("Pilihan tidak valid")
