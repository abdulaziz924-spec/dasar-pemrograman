# Deteksi Penyakit Pernapasan 

suhu = float(input("Masukkan suhu tubuh (°C): "))
napas = int(input("Masukkan frekuensi napas per menit: "))
spo2 = int(input("Masukkan kadar oksigen SpO2 (%): "))

if suhu >= 45 and napas >= 40 and spo2 <= 95:
    	print("Kemungkinan: terkena infeksi saluran pernapasan.")
elif suhu >= 40.5 and napas >= 35 and spo2 <= 90:
	print("kemungkinan: terkena asma.")
elif suhu >= 37.5 and  napas >= 25 and spo2 <= 85:
	print("kemungkinan: terkena flu.")
else:
	print("kondisi pernapasan normal.")