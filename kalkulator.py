
def tampilkan_menu():
    print("\n=== KALKULATOR INTERAKTIF ===")
    print("1. Penjumlahan")
    print("2. Pengurangan")
    print("3. Perkalian")
    print("4. Pembagian")
    print("5. Lihat Riwayat")
    print("6. Keluar")


def input_angka(pesan):
    while True:
        try:
            angka = float(input(pesan))
            return angka
        except ValueError:
            print("Error: Masukkan angka yang benar!")


riwayat = []

while True:
    tampilkan_menu()

    pilihan = input("Pilih menu (1-6): ")

    if pilihan == "6":
        print("Terima kasih telah menggunakan kalkulator!")
        break

    elif pilihan == "5":
        print("\n=== RIWAYAT PERHITUNGAN ===")
        if len(riwayat) == 0:
            print("Belum ada riwayat perhitungan.")
        else:
            for data in riwayat:
                print(data)

    elif pilihan in ["1", "2", "3", "4"]:
        angka1 = input_angka("Masukkan angka pertama: ")
        angka2 = input_angka("Masukkan angka kedua: ")

        if pilihan == "1":
            hasil = angka1 + angka2
            operasi = "Penjumlahan"

        elif pilihan == "2":
            hasil = angka1 - angka2
            operasi = "Pengurangan"

        elif pilihan == "3":
            hasil = angka1 * angka2
            operasi = "Perkalian"

        elif pilihan == "4":
            if angka2 == 0:
                print("Error: Tidak bisa membagi dengan nol!")
                continue
            hasil = angka1 / angka2
            operasi = "Pembagian"

        print("Hasil", operasi + ":", hasil)
        riwayat.append(
            f"{angka1} {operasi} {angka2} = {hasil}"
        )

    else:
        print("Pilihan tidak tersedia!")
