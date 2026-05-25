total_usia = 49
rasio_usia = 0.4

rasio_andi = int(rasio_usia * 5)
rasio_budi = int(5)
total_rasio = int(rasio_andi + rasio_budi)

umur_andi = int(total_usia * (rasio_andi / total_rasio))
umur_budi = int(total_usia * (rasio_budi / total_rasio))

print("Umur Andi sekrang adalah " + str(umur_andi) + " tahun")
print("Umur Budi sekrang adalah " + str(umur_budi) + " tahun")

print("Umur Andi 2 tahun lagi adalah " + str(umur_andi + 2) + " tahun")
print("Umur Budi 2 tahun lagi adalah " + str(umur_budi + 2) + " tahun")