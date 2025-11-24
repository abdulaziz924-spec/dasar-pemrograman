# Input data dasar

print("selamat datang: ")
nama_pengirim = input("Masukkan nama pengirim: ")
nama_penerima = input("Masukkan nama penerima: ")
barang = input("Masukkan nama barang: ")
alamat_penerima = input("masukkan alamat penerima: ")
tanggal_pengiriman = input("masukkan tanggal pengiriman: ")
tanggal_menerima_barang =input("masukkan tanggal menerima barang: ")

# Pilih layanan
print("\nPilih layanan:")
print("1. Reguler  - Rp 20.000 per kg")
print("2. Kilat    - Rp 30.000 per kg")
print("3. Ekspres  - Rp 50.000 per kg")

pilih_layanan = input("Masukkan pilihan layanan (1/2/3): ")
berat = float(input("Masukkan berat barang (kg): "))

# Tentukan biaya layanan
if pilih_layanan == "1":
    layanan = "Reguler"
    biaya_per_kg = 20000
elif pilih_layanan == "2":
    layanan = "Kilat"
    biaya_per_kg = 30000
elif pilih_layanan == "3":
    layanan = "Ekspres"
    biaya_per_kg = 50000
else:
    layanan = "Tidak diketahui"
    biaya_per_kg = 0

# Hitung total biaya
total_biaya = biaya_per_kg * berat

# pilih jarak
print("\npilih jarak:")
print("1. <= 10  - RP 10000 per km")
print("2. >= 20  - Rp 20000 per km")

pilih_jarak = input("masukkan pilih jarak (1/2)

# Tentukan biaya jarak
if pilih_jarak == "1":

# hitung total harga
total_harga = jarak * harga_per_km

# Output hasil
print("\n=== STRUK PENGIRIMAN ===")
print(f"Nama Pengirim  : {nama_pengirim}")
print(f"Nama Penerima  : {nama_penerima}")
print(f"Barang         : {barang}")
print(f"alamat penerima : {alamat_penerima}")
print(f"tanggal pengriman : {tanggal_pengiriman}")
print(f"tanggal menerima barang : {tanggal_menerima_barang}")
print(f"Layanan        : {layanan}")
print(f"Berat          : {berat} kg")
print(f"Biaya per kg   : Rp {biaya_per_kg}")
print(f"Total Biaya    : Rp {total_biaya}")
print("==========================")
