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
    elif pilihan in ["1", "2", "3", "4"]:
        print("Menu operasi berhasil dipilih.")
    else:
        print("Pilihan tidak tersedia!")