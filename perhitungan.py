"""Fungsi perhitungan biaya, status, dan ringkasan (tanpa akses file)."""

from config import (
    TARIF_PER_HARI,
    BATAS_HARI_TEPAT_WAKTU,
    STATUS_TERLAMBAT,
    STATUS_TEPAT_WAKTU,
)


def hitung_total_biaya(lama_pinjam):
    """Hitung total biaya sewa = lama pinjam x tarif per hari."""
    return lama_pinjam * TARIF_PER_HARI


def tentukan_status(lama_pinjam):
    """Tentukan status: TERLAMBAT jika lama pinjam > 7 hari."""
    if lama_pinjam > BATAS_HARI_TEPAT_WAKTU:
        return STATUS_TERLAMBAT
    return STATUS_TEPAT_WAKTU


def buat_data_peminjaman(kode_buku, judul_buku, peminjam, lama_pinjam):
    """Buat satu record peminjaman lengkap dengan biaya & status otomatis."""
    return {
        "no": 0,  # nomor diisi oleh nomori_ulang()
        "kode_buku": kode_buku,
        "judul_buku": judul_buku,
        "peminjam": peminjam,
        "lama_pinjam": lama_pinjam,
        "total_biaya": hitung_total_biaya(lama_pinjam),
        "status": tentukan_status(lama_pinjam),
    }


def perbarui_biaya_dan_status(data_peminjaman):
    """Hitung ulang total biaya dan status sebuah record (dipakai saat Update)."""
    lama_pinjam = data_peminjaman["lama_pinjam"]
    data_peminjaman["total_biaya"] = hitung_total_biaya(lama_pinjam)
    data_peminjaman["status"] = tentukan_status(lama_pinjam)


def nomori_ulang(daftar_peminjaman):
    """Beri nomor urut 1, 2, 3, ... pada seluruh record (setelah Delete)."""
    for urutan, data_peminjaman in enumerate(daftar_peminjaman, start=1):
        data_peminjaman["no"] = urutan


def hitung_ringkasan(daftar_peminjaman):
    """Hitung total biaya, rata-rata lama pinjam, dan jumlah terlambat."""
    jumlah_data = len(daftar_peminjaman)
    total_biaya = sum(item["total_biaya"] for item in daftar_peminjaman)
    total_hari = sum(item["lama_pinjam"] for item in daftar_peminjaman)
    rata_rata_lama = round(total_hari / jumlah_data, 2) if jumlah_data else 0
    jumlah_terlambat = sum(
        1 for item in daftar_peminjaman if item["status"] == STATUS_TERLAMBAT
    )
    return {
        "total_biaya": total_biaya,
        "rata_rata_lama": rata_rata_lama,
        "jumlah_terlambat": jumlah_terlambat,
    }
