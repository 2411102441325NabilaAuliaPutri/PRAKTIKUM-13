from dataclasses import dataclass

@dataclass
class BorrowData:
    """
    Model data peminjaman buku perpustakaan.

    Class ini hanya berfungsi untuk menyimpan data peminjaman,
    tanpa mengandung logika bisnis atau proses validasi.

    Attributes:
        member_name (str): Nama anggota perpustakaan.
        books_borrowed (int): Jumlah buku yang dipinjam.
        membership_active (bool): Status keanggotaan (aktif/tidak).
    """
    member_name: str
    books_borrowed: int
    membership_active: bool
