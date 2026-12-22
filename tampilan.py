"""Fungsi untuk menampilkan menu, tabel, dan ringkasan di terminal."""

from config import HEADER_KOLOM
from perhitungan import hitung_ringkasan


def format_rupiah(nilai):
    """Ubah angka menjadi teks Rupiah, contoh 14000 -> 'Rp 14.000'."""
    return "Rp " + f"{nilai:,.0f}".replace(",", ".")


def tampilkan_menu_utama():
    """Cetak tampilan menu utama aplikasi."""
    garis = "=" * 44
    print()
    print(garis)
    print("   APLIKASI PEMINJAMAN BUKU PERPUSTAKAAN")
    print(garis)
    print("  1. Tambah Peminjaman (Create)")
    print("  2. Lihat Data Peminjaman (Read)")
    print("  3. Ubah Data Peminjaman (Update)")
    print("  4. Hapus Data Peminjaman (Delete)")
    print("  5. Keluar")
    print(garis)


def tampilkan_tabel(daftar_peminjaman):
    """Cetak tabel data dengan border +, -, | di terminal."""
    baris_teks = [
        [str(i["no"]), i["kode_buku"], i["judul_buku"], i["peminjam"],
         str(i["lama_pinjam"]), format_rupiah(i["total_biaya"]), i["status"]]
        for i in daftar_peminjaman
    ]
    lebar_kolom = [
        max(len(HEADER_KOLOM[k]), *(len(b[k]) for b in baris_teks))
        for k in range(len(HEADER_KOLOM))
    ]
    garis = "+" + "+".join("-" * (lebar + 2) for lebar in lebar_kolom) + "+"

    def susun_baris(isi_baris):
        sel = [isi.ljust(lebar) for isi, lebar in zip(isi_baris, lebar_kolom)]
        return "| " + " | ".join(sel) + " |"

    print(garis)
    print(susun_baris(HEADER_KOLOM))
    print(garis)
    for isi_baris in baris_teks:
        print(susun_baris(isi_baris))
    print(garis)


def tampilkan_ringkasan(daftar_peminjaman):
    """Cetak ringkasan: total biaya, rata-rata lama pinjam, jumlah terlambat."""
    ringkasan = hitung_ringkasan(daftar_peminjaman)
    print(f"Total Biaya Peminjaman      : {format_rupiah(ringkasan['total_biaya'])}")
    print(f"Rata-rata Lama Pinjam       : {ringkasan['rata_rata_lama']:.2f} hari")
    print(f"Jumlah Peminjaman Terlambat : {ringkasan['jumlah_terlambat']}")


def tampilkan_daftar_no_kode(daftar_peminjaman):
    """Cetak daftar singkat No dan Kode Buku (untuk memilih data Update/Delete)."""
    print("\nDaftar Data:")
    for item in daftar_peminjaman:
        print(f"  {item['no']}. {item['kode_buku']}")
