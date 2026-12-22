"""Membaca dan menulis file Excel (termasuk styling dan baris ringkasan)."""

import os

from openpyxl import Workbook, load_workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side

from config import (
    NAMA_FILE_EXCEL, NAMA_SHEET, HEADER_KOLOM, LEBAR_KOLOM,
    TINGGI_BARIS_HEADER, FORMAT_RUPIAH, FORMAT_RATA_RATA, FORMAT_JUMLAH,
    LABEL_TOTAL_BIAYA, LABEL_RATA_RATA, LABEL_JUMLAH_TERLAMBAT,
)
from perhitungan import hitung_ringkasan, perbarui_biaya_dan_status

GARIS_TIPIS = Side(style="thin")
BORDER_TIPIS = Border(
    left=GARIS_TIPIS, right=GARIS_TIPIS, top=GARIS_TIPIS, bottom=GARIS_TIPIS
)


def file_excel_sudah_ada():
    """Cek apakah file Excel peminjaman sudah ada."""
    return os.path.exists(NAMA_FILE_EXCEL)


def muat_data_peminjaman():
    """Baca semua baris data dari Excel; kembalikan list kosong jika file belum ada."""
    if not file_excel_sudah_ada():
        return []
    try:
        workbook = load_workbook(NAMA_FILE_EXCEL)
        sheet = workbook.active
    except Exception as error:
        print(f"[!] Gagal membuka file Excel: {error}")
        return []

    daftar_peminjaman = []
    # Data dimulai baris 2; berhenti saat kolom No bukan angka (baris kosong/ringkasan)
    for baris in sheet.iter_rows(min_row=2, max_col=5, values_only=True):
        nomor, kode_buku, judul_buku, peminjam, lama_pinjam = baris
        if not isinstance(nomor, int) or lama_pinjam is None:
            break
        data_peminjaman = {
            "no": nomor,
            "kode_buku": str(kode_buku),
            "judul_buku": str(judul_buku),
            "peminjam": str(peminjam),
            "lama_pinjam": int(lama_pinjam),
            "total_biaya": 0,
            "status": "",
        }
        perbarui_biaya_dan_status(data_peminjaman)
        daftar_peminjaman.append(data_peminjaman)
    workbook.close()
    return daftar_peminjaman


def _tulis_header(sheet):
    """Tulis dan beri style baris header (bold, biru, latar kuning, tengah)."""
    for nomor_kolom, nama_header in enumerate(HEADER_KOLOM, start=1):
        sel = sheet.cell(row=1, column=nomor_kolom, value=nama_header)
        sel.font = Font(bold=True, color="0000FF")
        sel.fill = PatternFill(start_color="FFFF00", end_color="FFFF00", fill_type="solid")
        sel.alignment = Alignment(horizontal="center", vertical="center")
        sel.border = BORDER_TIPIS
    sheet.row_dimensions[1].height = TINGGI_BARIS_HEADER


def _tulis_baris_data(sheet, daftar_peminjaman):
    """Tulis seluruh data peminjaman mulai baris 2 dengan border tipis."""
    for indeks, item in enumerate(daftar_peminjaman):
        nomor_baris = indeks + 2
        nilai_baris = [
            item["no"], item["kode_buku"], item["judul_buku"], item["peminjam"],
            item["lama_pinjam"], item["total_biaya"], item["status"],
        ]
        for nomor_kolom, nilai in enumerate(nilai_baris, start=1):
            sel = sheet.cell(row=nomor_baris, column=nomor_kolom, value=nilai)
            sel.border = BORDER_TIPIS
            if nomor_kolom in (1, 5, 7):
                sel.alignment = Alignment(horizontal="center")
        sheet.cell(row=nomor_baris, column=6).number_format = FORMAT_RUPIAH


def _tulis_ringkasan(sheet, daftar_peminjaman):
    """Tulis 3 baris ringkasan setelah 1 baris kosong di bawah data terakhir."""
    ringkasan = hitung_ringkasan(daftar_peminjaman)
    baris_awal = len(daftar_peminjaman) + 3  # header + data + 1 baris kosong
    isi_ringkasan = [
        (LABEL_TOTAL_BIAYA, ringkasan["total_biaya"], FORMAT_RUPIAH),
        (LABEL_RATA_RATA, ringkasan["rata_rata_lama"], FORMAT_RATA_RATA),
        (LABEL_JUMLAH_TERLAMBAT, ringkasan["jumlah_terlambat"], FORMAT_JUMLAH),
    ]
    for urutan, (label, nilai, format_angka) in enumerate(isi_ringkasan):
        nomor_baris = baris_awal + urutan
        sheet.merge_cells(start_row=nomor_baris, start_column=1,
                          end_row=nomor_baris, end_column=5)
        sheet.cell(row=nomor_baris, column=1, value=label).font = Font(bold=True)
        sel_nilai = sheet.cell(row=nomor_baris, column=6, value=nilai)
        sel_nilai.number_format = format_angka
        sel_nilai.alignment = Alignment(horizontal="right")
        for nomor_kolom in range(1, 7):  # border untuk seluruh sel ringkasan
            sheet.cell(row=nomor_baris, column=nomor_kolom).border = BORDER_TIPIS


def simpan_data_peminjaman(daftar_peminjaman):
    """Tulis ulang seluruh file Excel: header, data, baris kosong, lalu ringkasan.

    Mengembalikan True jika berhasil, False jika gagal (mis. file sedang dibuka).
    """
    workbook = Workbook()
    sheet = workbook.active
    sheet.title = NAMA_SHEET

    _tulis_header(sheet)
    _tulis_baris_data(sheet, daftar_peminjaman)
    _tulis_ringkasan(sheet, daftar_peminjaman)

    for huruf_kolom, lebar in LEBAR_KOLOM.items():
        sheet.column_dimensions[huruf_kolom].width = lebar
    sheet.freeze_panes = "A2"  # header tidak ikut ter-scroll

    try:
        workbook.save(NAMA_FILE_EXCEL)
        return True
    except PermissionError:
        print(f"[!] Gagal menyimpan. Tutup file '{NAMA_FILE_EXCEL}' di Excel lalu coba lagi.")
        return False
