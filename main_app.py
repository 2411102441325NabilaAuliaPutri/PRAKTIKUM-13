from models import BorrowData
from services import (
    BorrowService,
    MinimumBookRule,
    BookLimitRule,
    MembershipStatusRule,
    Logger
)


def main():
    print("=== SISTEM PEMINJAMAN BUKU PERPUSTAKAAN ===")

    # RULES SUDAH DIGANTI / DITAMBAH
    rules = [
        MinimumBookRule(),       # ← RULE BARU
        BookLimitRule(),
        MembershipStatusRule()
    ]

    logger = Logger()
    service = BorrowService(rules, logger)

    # ===============================
    # CLI
    # ===============================

    name = input("Masukkan nama anggota: ")
    books = int(input("Masukkan jumlah buku yang dipinjam: "))
    status = input("Apakah keanggotaan aktif? (y/n): ")

    membership_active = True if status.lower() == "y" else False

    data = BorrowData(
        member_name=name,
        books_borrowed=books,
        membership_active=membership_active
    )

    print("\n--- HASIL VALIDASI ---")
    service.process(data)


if __name__ == "__main__":
    main()
