# #from statistics import mean

# hp_prices = [['iphone', 15000000], ['samsung', 1200000], ['oppo', 2000000], ['vivo', 2500000], ['xiaomi', 3000000]]

# def display_menu():
#     print("\n=== Menu ===")
#     print("1. Lihat Seluruh Data")
#     print("2. Keluar")

# def lihat_data():
#     print("\n=== Data Harga HP ===")

#     #jika data kosong
#     if not hp_prices:
#         print("Tidak ada data.")
#         return
    
#     #menampilkan setiap merek dan harganya
#     for hp, harga in hp_prices:
#         print(f"- {hp}: Rp{harga:,}")

# def main():
#     while True:
#         display_menu()
#         choice = input("Pilih menu (1-2): ")

#         if choice == '1':
#             lihat_data()
#         elif choice == '2':
#             print("Terima kasih telah menggunakan program ini.")
#             break
#         else:
#             print("Pilihan tidak valid. Silakan pilih lagi.")

# main()


data_menu = ["nasi goreng", "mie ayam", "sate ayam", "bakso", "soto ayam"]
data_harga_makanan = [15000, 12000, 20000, 25000, 30000]

def display_menu():
    print("\n=== Menu ===")
    print("1. Lihat Menu")
    print("2. Lihat Harga")
    print("3. Tambah menu")
    print("4. Cetak Struk")
    print("5. Keluar")

def lihat_menu():
    print("\n=== Menu Makanan ===")
    if not data_menu:
        print("Tidak ada data.")
        return
    for makanan in data_menu:
        print(f"- {makanan}")

def lihat_harga():
    print("\n=== Lihat Harga ===")
    nama = input("Masukkan nama makanan yang harganya ingin diketahui: ").strip().lower()
    for makanan, harga in zip(data_menu, data_harga_makanan):
        if makanan.lower() == nama:
            print(f"- {makanan}: Rp{harga:,}")
            return
    print("Maaf, menu tidak ditemukan.")

def tambah_menu():
    while True:
        display_menu()
        choice = input("Pilih menu (1-5): ").strip()
        if choice == '1':
            lihat_menu()
        elif choice == '2':
            lihat_harga()
        elif choice == '3':
            menu_baru = input("Masukkan nama makanan yang ingin ditambahkan: ").strip()
            try:
                harga_baru = int(input("Masukkan harga makanan: ").strip())
            except ValueError:
                print("Harga tidak valid. Gunakan angka tanpa pemisah.")
                continue
            data_menu.append(menu_baru)
            data_harga_makanan.append(harga_baru)
            print(f"{menu_baru} telah ditambahkan ke menu.")
        elif choice == '4':
            print("\n=== Struk Pesanan ===")
            if not data_menu:
                print("Tidak ada pesanan.")
            for makanan, harga in zip(data_menu, data_harga_makanan):
                print(f"- {makanan}: Rp{harga:,}")
        elif choice == '5':
            print("Terima kasih telah menggunakan program ini.")
            break
        else:
            print("Pilihan tidak valid. Silakan pilih lagi.")

tambah_menu()
