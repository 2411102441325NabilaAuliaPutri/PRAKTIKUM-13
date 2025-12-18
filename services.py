from abc import ABC, abstractmethod
from typing import List
from models import BorrowData


# =====================================
# ABSTRAKSI ATURAN VALIDASI
# =====================================

class BorrowRule(ABC):
    """
    Kontrak umum untuk semua aturan peminjaman.
    """

    @abstractmethod
    def validate(self, data: BorrowData) -> bool:
        pass


# =====================================
# ATURAN VALIDASI
# =====================================

class MinimumBookRule(BorrowRule):
    """
    Validasi minimal jumlah buku (> 0).
    """

    def validate(self, data: BorrowData) -> bool:
        if data.books_borrowed <= 0:
            print("❌ Jumlah buku harus lebih dari 0.")
            return False
        return True


class BookLimitRule(BorrowRule):
    """
    Validasi batas jumlah buku (maksimal 3).
    """

    def validate(self, data: BorrowData) -> bool:
        if data.books_borrowed > 3:
            print("❌ Jumlah buku melebihi batas (maksimal 3 buku).")
            return False
        return True


class MembershipStatusRule(BorrowRule):
    """
    Validasi status keanggotaan.
    """

    def validate(self, data: BorrowData) -> bool:
        if not data.membership_active:
            print("❌ Status keanggotaan tidak aktif.")
            return False
        return True


# =====================================
# LOGGER
# =====================================

class Logger:
    """
    Logger sederhana untuk mencatat aktivitas.
    """

    def log(self, message: str):
        print(f"[LOG] {message}")


# =====================================
# SERVICE UTAMA
# =====================================

class BorrowService:
    """
    Menjalankan seluruh aturan peminjaman buku.
    """

    def __init__(self, rules: List[BorrowRule], logger: Logger):
        self.rules = rules
        self.logger = logger

    def process(self, data: BorrowData) -> bool:
        self.logger.log(
            f"Memulai validasi peminjaman untuk anggota: {data.member_name}"
        )

        for rule in self.rules:
            if not rule.validate(data):
                self.logger.log(
                    f"Peminjaman ditolak untuk anggota: {data.member_name}"
                )
                print("❌ Peminjaman ditolak.")
                return False

        self.logger.log(
            f"Peminjaman disetujui untuk anggota: {data.member_name}"
        )
        print("✅ Semua validasi berhasil. Peminjaman disetujui.")
        return True
