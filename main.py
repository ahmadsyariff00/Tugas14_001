"""Titik masuk aplikasi: hanya menampilkan menu dan memanggil fungsi CRUD."""

from crud import (
    tambah_peminjaman, lihat_data_peminjaman,
    ubah_data_peminjaman, hapus_data_peminjaman,
)
from tampilan import tampilkan_menu_utama


def jalankan_aplikasi():
    """Loop menu utama sampai pengguna memilih Keluar."""
    while True:
        tampilkan_menu_utama()
        pilihan = input("Pilih menu [1-5]: ").strip()

        if pilihan == "1":
            tambah_peminjaman()
        elif pilihan == "2":
            lihat_data_peminjaman()
        elif pilihan == "3":
            ubah_data_peminjaman()
        elif pilihan == "4":
            hapus_data_peminjaman()
        elif pilihan == "5":
            print("\nTerima kasih. Program selesai.")
            break
        else:
            print("[!] Pilihan tidak valid. Masukkan angka 1 sampai 5.")


if __name__ == "__main__":
    jalankan_aplikasi()
