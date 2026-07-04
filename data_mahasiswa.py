
# TUGAS SESI 10 - DASAR PEMROGRAMAN

data_mahasiswa = []

jumlah_mahasiswa = 3

# Meminta input data sebanyak 3 mahasiswa
for i in range(jumlah_mahasiswa):
    print(f"\nMasukkan data mahasiswa ke-{i + 1}")
    nim = input("NIM   : ")
    nama = input("Nama  : ")
    nilai = float(input("Nilai : "))

    # Setiap data mahasiswa disimpan dalam bentuk dictionary
    mahasiswa = {
        "NIM": nim,
        "Nama": nama,
        "Nilai": nilai
    }

    # Dictionary mahasiswa dimasukkan ke dalam list data_mahasiswa
    data_mahasiswa.append(mahasiswa)

# Menampilkan seluruh data mahasiswa setelah semua data dimasukkan
print("\n" + "=" * 45)
print("DATA NILAI MAHASISWA")
print("=" * 45)

for i, mhs in enumerate(data_mahasiswa, start=1):
    print(f"\nMahasiswa ke-{i}")
    print(f"NIM   : {mhs['NIM']}")
    print(f"Nama  : {mhs['Nama']}")
    print(f"Nilai : {mhs['Nilai']}")

print("\n" + "=" * 45)
