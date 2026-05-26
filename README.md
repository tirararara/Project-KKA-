# 🍜 Program Menu Makanan Python

## Deskripsi
Program ini adalah aplikasi sederhana menggunakan bahasa Python untuk mengelola menu makanan.

Fitur yang tersedia:
- Melihat daftar menu makanan
- Melihat harga makanan
- Menambahkan menu baru
- Mencetak struk pesanan
- Menu interaktif sederhana

---

## Code Program

```python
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
```

---

## Cara Menjalankan Program

### 1. Install Python
Download Python di website resmi:

https://www.python.org/

---

### 2. Simpan File
Contoh nama file:

```bash
menu_makanan.py
```

---

### 3. Jalankan Program

Buka terminal lalu ketik:

```bash
python menu_makanan.py
```

---

## Contoh Output

```text
=== Menu ===
1. Lihat Menu
2. Lihat Harga
3. Tambah menu
4. Cetak Struk
5. Keluar

Pilih menu (1-5): 1

=== Menu Makanan ===
- nasi goreng
- mie ayam
- sate ayam
- bakso
- soto ayam
```

---

## Penjelasan Function

### `display_menu()`
Function untuk menampilkan menu utama program.

### `lihat_menu()`
Function untuk menampilkan daftar makanan.

### `lihat_harga()`
Function untuk melihat harga makanan berdasarkan nama menu.

### `tambah_menu()`
Function utama untuk menjalankan seluruh fitur program.

---

## Materi Python yang Digunakan
- Variable
- List
- Function
- If Else
- While Loop
- Try Except
- Input Output
- Perulangan For

---

## Kekurangan Program
Program ini masih sederhana karena:
- Data belum tersimpan permanen
- Belum menggunakan database
- Tampilan masih berbasis terminal
- Belum ada fitur hapus menu

---

## Author
Dibuat menggunakan Python.
