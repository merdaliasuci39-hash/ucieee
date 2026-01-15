# Program Bangun Datar
# Menghitung Luas dan Keliling

# ===== FUNGSI =====
def persegi(sisi):
    luas = sisi * sisi
    keliling = 4 * sisi
    return luas, keliling

def persegi_panjang(panjang, lebar):
    luas = panjang * lebar
    keliling = 2 * (panjang + lebar)
    return luas, keliling

def segitiga(alas, tinggi, sisi1, sisi2):
    luas = 0.5 * alas * tinggi
    keliling = alas + sisi1 + sisi2
    return luas, keliling

def lingkaran(jari):
    phi = 3.14
    luas = phi * jari * jari
    keliling = 2 * phi * jari
    return luas, keliling


# ===== PROGRAM UTAMA =====
ulang = "y"

while ulang == "y":
    print("\n=== MENU BANGUN DATAR ===")
    print("1. Persegi")
    print("2. Persegi Panjang")
    print("3. Segitiga")
    print("4. Lingkaran")
    print("0. Keluar")

    pilihan = int(input("Masukkan pilihan: "))

    if pilihan == 1:
        sisi = float(input("Masukkan sisi: "))
        luas, keliling = persegi(sisi)

    elif pilihan == 2:
        panjang = float(input("Masukkan panjang: "))
        lebar = float(input("Masukkan lebar: "))
        luas, keliling = persegi_panjang(panjang, lebar)

    elif pilihan == 3:
        alas = float(input("Masukkan alas: "))
        tinggi = float(input("Masukkan tinggi: "))
        sisi1 = float(input("Masukkan sisi miring 1: "))
        sisi2 = float(input("Masukkan sisi miring 2: "))
        luas, keliling = segitiga(alas, tinggi, sisi1, sisi2)

    elif pilihan == 4:
        jari = float(input("Masukkan jari-jari: "))
        luas, keliling = lingkaran(jari)

    elif pilihan == 0:
        print("Program selesai.")
        break

    else:
        print("Pilihan tidak valid.")
        continue

    print("\n--- HASIL ---")
    print("Luas     =", luas)
    print("Keliling =", keliling)

    ulang = input("\nHitung lagi? (y/n): ")