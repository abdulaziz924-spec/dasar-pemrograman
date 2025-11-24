pendapatan = input("pendapatan: ")
biaya = input("biaya: ")
jumlah_karyawan = input("jumlah_karyawan: ")
if int(pendapatan) > int(biaya) and int(jumlah_karyawan) < 100:
	print("mengunakan and : pendapatan =", biaya, jumlah_karyawan)

elif int(pendapatan) > int(biaya) or int(jumlah_karyawan) < 100:
	print("menggunakan or : pendapatan =", biaya, jumlah_karyawan)

else:
	print("pendapatan =", biaya, jumlah_karyawan)