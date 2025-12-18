# Praktikum 13 - POS App dengan CLI dan OCP/DIP

## Deskripsi
Praktikum 13 ini bertujuan untuk:
1. Mengintegrasikan **Command Line Interface (CLI)** untuk aplikasi POS.
2. Menerapkan **Open/Closed Principle (OCP)** dan **Dependency Inversion Principle (DIP)** dalam sistem pembayaran.

Pada praktikum ini, user dapat memilih metode pembayaran dan melakukan simulasi peminjaman buku melalui CLI. Selain itu, dibuat class baru `DebitCardPayment` untuk memenuhi prinsip OCP/DIP.

---

## Struktur Repository
PRAKTIKUM-13/
│
├─ main_app.py # Titik masuk aplikasi, mengintegrasikan CLI
├─ models.py # Model data (misal BorrowData)
├─ services.py # Berisi interface IPaymentProcessor dan class pembayaran (CashPayment, DebitCardPayment)
├─ repositories.py # Berisi data storage / repository
└─ README.md # Dokumentasi praktikum


---

## Cara Menjalankan Aplikasi
1. Pastikan Python sudah terinstall di komputer.  
2. Buka terminal / CMD, masuk ke folder proyek:  
```bash

---

## cd "C:\path\to\PRAKTIKUM-13"

python main_app.py
Ikuti menu CLI yang muncul:

Pilih menu sesuai kebutuhan (pinjam buku, daftar buku, keluar, dll)

Pilih metode pembayaran (DebitCardPayment sudah diatur sebagai default)

Fitur Praktikum 13
1. CLI Loop

User dapat terus berinteraksi dengan aplikasi sampai memilih keluar.

Menu menampilkan opsi peminjaman buku, daftar buku, dan keluar.

2. OCP/DIP Challenge

Dibuat class baru DebitCardPayment yang mengimplementasikan interface IPaymentProcessor.

Titik masuk aplikasi (main_app.py) menggunakan DebitCardPayment() tanpa mengubah kelas PosApp.

3. Data Models

BorrowData di models.py menyimpan informasi peminjaman buku.

Menyimpan data seperti nama buku, tanggal peminjaman, dan user yang meminjam.

4. Repository Pattern

repositories.py bertugas menyimpan dan mengelola data buku/peminjaman.

Memisahkan logika penyimpanan dari logika aplikasi utama.

Catatan Penting

Semua perubahan sudah sesuai instruksi praktikum:
Loop CLI lengkap.

DebitCardPayment dibuat dan digunakan sebagai metode pembayaran.

Branch utama main.

Kelas PosApp tidak diubah sama sekali.

Pastikan Python terinstall dan jalankan aplikasi melalui terminal/CMD.

Commit pertama (Initial commit) sudah ada, semua file proyek di-push ke GitHub.

---
