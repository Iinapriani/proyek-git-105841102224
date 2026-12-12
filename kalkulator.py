
def tampilkan_menu():
    print("\n=== KALKULATOR INTERAKTIF ===")
    print("1. Penjumlahan")
    print("2. Pengurangan")
    print("3. Perkalian")
    print("4. Pembagian")
    print("5. Keluar")


def input_angka(pesan):
    while True:
        try:
            angka = float(input(pesan))
            return angka
        except ValueError:
            print("Error: Masukkan angka yang benar!")


while True:
    tampilkan_menu()

    pilihan = input("Pilih menu (1-5): ")

    if pilihan == "5":
        print("Terima kasih telah menggunakan kalkulator!")
        break

    elif pilihan in ["1", "2", "3", "4"]:
        angka1 = input_angka("Masukkan angka pertama: ")
        angka2 = input_angka("Masukkan angka kedua: ")

        if pilihan == "1":
            hasil = angka1 + angka2
            print("Hasil penjumlahan:", hasil)

        elif pilihan == "2":
            hasil = angka1 - angka2
            print("Hasil pengurangan:", hasil)

        elif pilihan == "3":
            hasil = angka1 * angka2
            print("Hasil perkalian:", hasil)

        elif pilihan == "4":
            if angka2 == 0:
                print("Error: Tidak bisa membagi dengan nol!")
            else:
                hasil = angka1 / angka2
                print("Hasil pembagian:", hasil)

    else:
        print("Pilihan tidak tersedia!")
