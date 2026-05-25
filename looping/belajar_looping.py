# for
# for i in range(2, 11, 2):
#     print(i)

# buah_buahan = ["apel", "jeruk", "mangga", "pisang"]
# for buah in buah_buahan:
#     print(buah)

# for
# for i in range(1, 6):
#     print(i)

# while
# i = 1
# while i <= 5:
#     print(i)
#     i += 1

# password = "" 

# while password != "python123":
#     password = input("Masukan Passowrd: ")

#     print("Login Berhasil")

# break
# for i in range(1, 10):
#     if i == 5:
#         break
#     print(i)

# continue
# for i in range(1, 6):
#     if i == 3:
#         continue
#     print(i)

# CONTOH SOAL 1
# belanjaan ditemukan
# daftar_belanja = ["susu", "roti", "telur", "sayur", "buah"]
# for belanjaan in daftar_belanja:
#     if belanjaan == "telur":
#         print("telur ditemukan")
#         break

# CONTOH SOAL 2
# menghitung domba
# jumlah_domba = 10
# for i in range(jumlah_domba):
#     print(f"Domba ke-{i}")


# CONTOH SOAL 3
# menghitung merek yang lebih dari 5 karakter
# phones = ['iPhone', 'Samsung', 'Xiaomi', 'Oppo', 'Vivo', 'Xiaomi', 'Realme']
# for phone in phones:
#     if len(phone) > 5:
#         print(phone)

# CONTOH SOAL 4
# untuk mengirim email ke setiap pelanggan dalam pelanggan_baru
# tetapi melewati pelanggan yang ada di daftar pelanggan_telah_menerima
# pelanggan_baru = ["andri@example.com", "budi@example.com", "citra@example.com", "david@example.com"]
# pelanggan_telah_menerima = ["budi@example.com" , "citra@example.com"]
# for pelanggan in pelanggan_baru:
#     if pelanggan in pelanggan_telah_menerima:
#         continue
#     print(f"Email dikirim ke {pelanggan}")

# CONTOH SOAL 5
# loop untuk membbaca suhu dari daftar suhu_sensor dan
# berhenti ketika tiga pembacaan terakhir adalah sama
suhu_sensor = [22, 23, 23, 23, 23, 22, 22, 22, 22]
index = 0
jumlah_stabil = 0   
suhu_sebelumnnya = None
while index < len(suhu_sensor):
    suhu = suhu_sensor[index]
    print(f"Pembacaan suhu: {suhu}")
    
    if suhu == suhu_sebelumnnya:
        jumlah_stabil += 1
    else:
        jumlah_stabil = 1
    
    if jumlah_stabil == 3:
        print("Suhu stabil, menghentikan pembacaan.")
        break
    
    suhu_sebelumnnya = suhu
    index += 1  