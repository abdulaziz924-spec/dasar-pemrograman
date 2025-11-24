gejala1 = input("masukkan gejala 1 = :")
gejala2 = input("masukkan gejala 2 = :")
if gejala1 == "tidak bisa menyala" and gejala2 == "baterai rusak":
	print("kerusakan baterai")

elif gejala1 == "keyboard rusak" and gejala2 == "tombol mengetik sendiri":
	print("kerusakan keyboard")

elif gejala1 == "laptop lambat" and gejala2 == "muncul suara":
	print("kerusakan hardisk")
else:
	print("tidak ada di data")