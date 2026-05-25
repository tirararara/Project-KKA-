jarak = 120
kecepatan_a = 60
kecepatan_b = 40
waktu_berangkat = 9

waktu_bertemu = jarak / (kecepatan_a + kecepatan_b)
jam_bertemu = int(waktu_berangkat + waktu_bertemu)
menit_bertemu = ((waktu_bertemu - jam_bertemu) * 60)

print ("Mobil A dan Mobil B akan bertemu pada pukul", jam_bertemu, )