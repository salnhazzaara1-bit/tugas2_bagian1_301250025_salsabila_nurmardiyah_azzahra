# Program input data pengguna

# Meminta input dari pengguna
nama = input("Masukkan nama lengkap: ")
umur = int(input("Masukkan umur (tahun): "))
berat = float(input("Masukkan berat badan (kg): "))
status_input = input("Status mahasiswa aktif (True/False): ")

# Mengubah input status ke boolean
status = True if status_input.lower() == "true" else False

# Menampilkan hasil
print("\n=== Data Pengguna ===")
print("Nama:", nama)
print("Umur:", umur, "tahun")
print("Berat badan:", berat, "kg")
print("Status mahasiswa aktif:", status)
