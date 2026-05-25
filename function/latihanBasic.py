#f tanpa parameter
# def hai():
#     print("hallo")

# hai()

#f dengan parameter
# def salam(nama):
#     print("Hello, nama")

# salam("TB")

#f dengan banyak parameter
# def data(nama, umur):
#     print("nama:", nama)
#     print("umur:", umur)

# data("arcen", 17)

#f dengan return
# def tambah(a, b):
#     return a + b

# hasil = tambah(5, 3)
# print(hasil)

#f dengan retrun 2
# def luas_persegi(s):
#     return s * s

# hasil = luas_persegi(4)
# print(hasil + 10)

#f dengan return 3
# def hitung_gaji(gaji_pokok, bonus):
#     return gaji_pokok + bonus

# gaji_archen = hitung_gaji(3000000, 500000)
# pajak = gaji_archen * 0.1

# print("Gaji Bersih:", gaji_archen - pajak)

#f dengan return 5
# def rata_rata(nilai1, nilai2, nilai3):
#     return (nilai1 + nilai2 + nilai3) / 3

# hasil = rata_rata(80, 90, 100)
# print("Rata-rata:", hasil)

#f dengan menggunakan if else
def login(username, password):    
    if username == "admin" and password == "123":
        return "Login Berhasil"
    else:
        return "Login Gagal"
    
print(login("admin", "123"))
print(login("admin", "456"))