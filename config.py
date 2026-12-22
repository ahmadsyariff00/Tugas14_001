"""Konfigurasi dan konstanta aplikasi peminjaman buku perpustakaan."""

NAMA_FILE_EXCEL = "peminjaman_buku.xlsx"
NAMA_SHEET = "Peminjaman"

TARIF_PER_HARI = 2000          # tarif tetap Rp 2.000 per hari
BATAS_HARI_TEPAT_WAKTU = 7     # lebih dari 7 hari = TERLAMBAT

STATUS_TERLAMBAT = "TERLAMBAT"
STATUS_TEPAT_WAKTU = "TEPAT WAKTU"

# Header kolom Excel (A sampai G)
HEADER_KOLOM = [
    "No", "Kode Buku", "Judul Buku", "Peminjam",
    "Lama Pinjam", "Total Biaya", "Status",
]

# Label baris ringkasan
LABEL_TOTAL_BIAYA = "Total Biaya Peminjaman"
LABEL_RATA_RATA = "Rata-rata Lama Pinjam"
LABEL_JUMLAH_TERLAMBAT = "Jumlah Peminjaman Terlambat"

# Format angka Excel
FORMAT_RUPIAH = '"Rp"#,##0'
FORMAT_RATA_RATA = "0.00"
FORMAT_JUMLAH = "0"

# Ukuran tampilan Excel
LEBAR_KOLOM = {"A": 5, "B": 12, "C": 30, "D": 20, "E": 13, "F": 16, "G": 15}
TINGGI_BARIS_HEADER = 25
