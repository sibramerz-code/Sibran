# Nama yang diberikan
nama = "Sibran Amanah Siabang"

# Ubah nama ke huruf kecil 
nama = nama.lower()

# Ubah nama menjadi list lalu urutkan
huruf = list(nama)
huruf.sort()

# Karakter yang ingin dicari
cari = 'a'

# Proses binary search
kiri = 0
kanan = len(huruf) - 1
ketemu = -1

# Binary search untuk mencari huruf 'a'
while kiri <= kanan:
    tengah = (kiri + kanan) // 2

    if huruf[tengah] == cari:
        ketemu = tengah
        break
    elif huruf[tengah] < cari:
        kiri = tengah + 1
    else:
        kanan = tengah - 1

# Menampilkan hasil
print("Data setelah diurutkan:", huruf)

if ketemu != -1:
    print("Huruf", cari, "ditemukan di index", ketemu)
else:
    print("Huruf tidak ditemukan")