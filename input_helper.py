"""Fungsi bantu untuk input dari pengguna beserta validasinya."""


def minta_teks_wajib(pesan):
    """Minta input teks yang tidak boleh kosong; ulangi sampai terisi."""
    while True:
        teks = input(pesan).strip()
        if teks:
            return teks
        print("[!] Input tidak boleh kosong.")


def minta_lama_pinjam(pesan):
    """Minta lama pinjam berupa bilangan bulat >= 1; ulangi jika tidak valid."""
    while True:
        try:
            lama_pinjam = int(input(pesan).strip())
        except ValueError:
            print("[!] Lama Pinjam harus berupa angka bilangan bulat.")
            continue
        if lama_pinjam < 1:
            print("[!] Lama Pinjam minimal 1 hari.")
            continue
        return lama_pinjam


def minta_lama_pinjam_opsional(pesan):
    """Seperti minta_lama_pinjam, tetapi ENTER kosong mengembalikan None (tidak diubah)."""
    while True:
        teks = input(pesan).strip()
        if teks == "":
            return None
        try:
            lama_pinjam = int(teks)
        except ValueError:
            print("[!] Lama Pinjam harus berupa angka bilangan bulat.")
            continue
        if lama_pinjam < 1:
            print("[!] Lama Pinjam minimal 1 hari.")
            continue
        return lama_pinjam


def minta_konfirmasi(pesan):
    """Minta jawaban y/n; kembalikan True jika 'y'."""
    while True:
        jawaban = input(pesan).strip().lower()
        if jawaban in ("y", "n"):
            return jawaban == "y"
        print("[!] Jawab dengan 'y' atau 'n'.")


def minta_nomor_data(pesan, jumlah_data):
    """Minta nomor data yang valid (1..jumlah_data); kembalikan None jika tidak valid."""
    try:
        nomor = int(input(pesan).strip())
    except ValueError:
        print("[!] Nomor harus berupa angka.")
        return None
    if nomor < 1 or nomor > jumlah_data:
        print(f"[!] Nomor {nomor} tidak ditemukan. Pilih antara 1 sampai {jumlah_data}.")
        return None
    return nomor
