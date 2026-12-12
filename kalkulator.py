
def tampilkan_menu():
    print("\n=== KALKULATOR INTERAKTIF ===")
    print("1. Penjumlahan")
    print("2. Pengurangan")
    print("3. Perkalian")
    print("4. Pembagian")
    print("5. Keluar")


while True:
    tampilkan_menu()

    pilihan = input("Pilih menu (1-5): ")

    if pilihan == "5":
        print("Terima kasih telah menggunakan kalkulator!")
        break

    elif pilihan == "1":
        angka1 = float(input("Masukkan angka pertama: "))
        angka2 = float(input("Masukkan angka kedua: "))
        hasil = angka1 + angka2
        print("Hasil penjumlahan:", hasil)

    elif pilihan == "2":
        angka1 = float(input("Masukkan angka pertama: "))
        angka2 = float(input("Masukkan angka kedua: "))
        hasil = angka1 - angka2
        print("Hasil pengurangan:", hasil)

    elif pilihan == "3":
        angka1 = float(input("Masukkan angka pertama: "))
        angka2 = float(input("Masukkan angka kedua: "))
        hasil = angka1 * angka2
        print("Hasil perkalian:", hasil)

    elif pilihan == "4":
        angka1 = float(input("Masukkan angka pertama: "))
        angka2 = float(input("Masukkan angka kedua: "))
        if angka2 == 0:
            print("Error: Tidak bisa membagi dengan nol!")
        else:
            hasil = angka1 / angka2
            print("Hasil pembagian:", hasil)

    else:
        print("Pilihan tidak tersedia!")
