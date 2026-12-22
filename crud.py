"""Logika CRUD (Create, Read, Update, Delete) peminjaman buku."""

from excel_handler import muat_data_peminjaman, simpan_data_peminjaman
from input_helper import (
    minta_teks_wajib, minta_lama_pinjam, minta_lama_pinjam_opsional,
    minta_konfirmasi, minta_nomor_data,
)
from perhitungan import buat_data_peminjaman, nomori_ulang, perbarui_biaya_dan_status
from tampilan import (
    tampilkan_tabel, tampilkan_ringkasan, tampilkan_daftar_no_kode, format_rupiah,
)

KATA_BERHENTI = "selesai"


def tambah_peminjaman():
    """CREATE: tambah satu atau beberapa data peminjaman ke file Excel."""
    daftar_peminjaman = muat_data_peminjaman()  # file belum ada -> list kosong
    print("\n--- TAMBAH PEMINJAMAN ---")
    print(f"(Ketik '{KATA_BERHENTI}' pada Kode Buku untuk berhenti)")

    jumlah_ditambah = 0
    while True:
        kode_buku = input("\nKode Buku    : ").strip()
        if kode_buku.lower() == KATA_BERHENTI:
            break
        if not kode_buku:
            print("[!] Kode Buku tidak boleh kosong.")
            continue
        judul_buku = minta_teks_wajib("Judul Buku   : ")
        peminjam = minta_teks_wajib("Peminjam     : ")
        lama_pinjam = minta_lama_pinjam("Lama Pinjam (hari): ")

        data_baru = buat_data_peminjaman(kode_buku, judul_buku, peminjam, lama_pinjam)
        daftar_peminjaman.append(data_baru)
        nomori_ulang(daftar_peminjaman)

        if simpan_data_peminjaman(daftar_peminjaman):
            jumlah_ditambah += 1
            print(f"[OK] Tersimpan. Total Biaya: {format_rupiah(data_baru['total_biaya'])}"
                  f" | Status: {data_baru['status']}")
        else:
            daftar_peminjaman.pop()  # batalkan jika gagal disimpan
            nomori_ulang(daftar_peminjaman)

    print(f"\n{jumlah_ditambah} data peminjaman ditambahkan.")


def lihat_data_peminjaman():
    """READ: tampilkan seluruh data dan ringkasan di terminal."""
    daftar_peminjaman = muat_data_peminjaman()
    print("\n--- DATA PEMINJAMAN ---")
    if not daftar_peminjaman:
        print("Belum ada data peminjaman. Silakan tambah data lewat menu 1.")
        return
    tampilkan_tabel(daftar_peminjaman)
    tampilkan_ringkasan(daftar_peminjaman)


def ubah_data_peminjaman():
    """UPDATE: ubah data berdasarkan No; ENTER kosong = field tidak diubah."""
    daftar_peminjaman = muat_data_peminjaman()
    print("\n--- UBAH DATA PEMINJAMAN ---")
    if not daftar_peminjaman:
        print("Belum ada data peminjaman yang bisa diubah.")
        return

    tampilkan_daftar_no_kode(daftar_peminjaman)
    nomor = minta_nomor_data("\nPilih No data yang diubah: ", len(daftar_peminjaman))
    if nomor is None:
        return

    data_lama = daftar_peminjaman[nomor - 1]
    print("\nTekan ENTER tanpa mengetik untuk tidak mengubah field.")
    kode_baru = input(f"Kode Buku   [{data_lama['kode_buku']}]: ").strip()
    judul_baru = input(f"Judul Buku  [{data_lama['judul_buku']}]: ").strip()
    peminjam_baru = input(f"Peminjam    [{data_lama['peminjam']}]: ").strip()
    lama_baru = minta_lama_pinjam_opsional(f"Lama Pinjam [{data_lama['lama_pinjam']}]: ")

    # Salinan sementara agar data asli aman jika dibatalkan
    data_baru = dict(data_lama)
    if kode_baru:
        data_baru["kode_buku"] = kode_baru
    if judul_baru:
        data_baru["judul_buku"] = judul_baru
    if peminjam_baru:
        data_baru["peminjam"] = peminjam_baru
    if lama_baru is not None:
        data_baru["lama_pinjam"] = lama_baru
    perbarui_biaya_dan_status(data_baru)

    print("\nData setelah diubah:")
    tampilkan_tabel([data_baru])

    if not minta_konfirmasi("Simpan perubahan? (y/n): "):
        print("Perubahan dibatalkan.")
        return
    daftar_peminjaman[nomor - 1] = data_baru
    if simpan_data_peminjaman(daftar_peminjaman):
        print("[OK] Data berhasil diubah dan ringkasan diperbarui.")


def hapus_data_peminjaman():
    """DELETE: hapus data berdasarkan No, lalu renumber agar tetap berurutan."""
    daftar_peminjaman = muat_data_peminjaman()
    print("\n--- HAPUS DATA PEMINJAMAN ---")
    if not daftar_peminjaman:
        print("Belum ada data peminjaman yang bisa dihapus.")
        return

    tampilkan_daftar_no_kode(daftar_peminjaman)
    nomor = minta_nomor_data("\nPilih No data yang dihapus: ", len(daftar_peminjaman))
    if nomor is None:
        return

    data_dipilih = daftar_peminjaman[nomor - 1]
    print(f"\nData yang akan dihapus: {data_dipilih['kode_buku']} - "
          f"{data_dipilih['judul_buku']} ({data_dipilih['peminjam']})")
    if not minta_konfirmasi("Yakin hapus data ini? (y/n): "):
        print("Penghapusan dibatalkan.")
        return

    daftar_peminjaman.pop(nomor - 1)   # data di bawahnya otomatis bergeser ke atas
    nomori_ulang(daftar_peminjaman)    # No kembali 1, 2, 3, ...
    if simpan_data_peminjaman(daftar_peminjaman):  # ringkasan ditulis ulang di bawah tabel
        print("[OK] Data berhasil dihapus.")
