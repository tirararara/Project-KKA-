massa = 67
tinggi = 178
# kalo mau bbuletin hasilnya bisa pake round(let, 2) untuk membulatkan ke 2 angka dibelakang koma

let = float(massa) / float(tinggi/100)**2
if let < 18.5:  
    print("IMT =", let, "berat badan kurang")
elif let >= 18.5 and let <= 24.9:
    print("IMT =", let, "berat badan normal")
elif let >= 25.0 and let <= 29.9:
    print("IMT =", let, "berat badan berlebih") 
elif let >= 30.0 and let <= 34.9:
    print("IMT =", let, "berat badan sangat berlebih")
else:
    print("IMT =", let, "obesitas")