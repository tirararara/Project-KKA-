nilai = int(input("Masukkan nilai anda: "))

if nilai > 100 or nilai < 0:
    print("Nilai tidak valid")
elif nilai >= 90 and nilai <= 100:
    print("Nilai anda A")
elif nilai >= 80 and nilai < 89:
    print("Nilai anda B")
elif nilai >= 70 and nilai < 79:
    print("Nilai anda C")
elif nilai >= 60 and nilai < 69:
    print("Nilai anda E")
else:
    print("Anda Tidak Lulus")