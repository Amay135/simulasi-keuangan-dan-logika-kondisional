# Simulasi Keuangan & Logika Pengondisian Python

Repositori ini berisi kumpulan skrip Python yang mengimplementasikan berbagai logika pemrograman untuk menyelesaikan masalah dunia nyata. Proyek ini dibagi menjadi tiga topik utama: **Simulasi Keuangan & Amortisasi Pinjaman**, **Klasifikasi Sensor dengan Logika Kondisional**, dan **Sistem Validasi Retur Barang**.

## Daftar File & Deskripsi

### 1. Simulasi Keuangan & Pinjaman (`satu.py`, `satunew.py`, `uts.py`)
Berkas-berkas ini mensimulasikan perhitungan cicilan pinjaman dengan skema bunga menurun, lengkap dengan penanganan kondisi khusus:
* `satu.py`: Simulasi pinjaman dengan validasi awal. Jika cicilan terlalu kecil hingga tidak mampu membayar bunga, sistem akan otomatis berhenti (*break*) untuk menghindari *infinite loop*.
* `satunew.py`: Simulasi dasar perhitungan bunga berjalan dan pengurangan sisa pokok pinjaman per bulan.
* `uts.py`: Simulasi keuangan tingkat lanjut yang menangani kasus akumulasi **tunggakan bunga**. Jika pembayaran bulanan di bawah total bunga, sisa bunga akan diakumulasikan ke bulan berikutnya dengan batas aman maksimal 100 bulan berjalan.

### 2. Klasifikasi Kondisi Sensor Lingkungan (`dua1.py`, `dua2.py`, `duacoba.py`)
Implementasi berbagai metode untuk mengklasifikasikan status bahaya berdasarkan parameter suhu dan kelembaban:
* `dua1.py`: Klasifikasi menggunakan struktur *Nested IF* (percabangan bersarang) konvensional.
* `dua2.py`: Optimasi struktur kode menggunakan fungsi anonim (`lambda`) di dalam *list of dictionaries* untuk memetakan aturan kondisi secara lebih bersih.
* `duacoba.py`: Pendekatan *Lookup Table* berbasis *dictionary matrix* untuk mempercepat pencarian status kondisi berdasarkan pembulatan nilai sensor.

### 3. Logika Validasi Pengembalian Barang (`tiga1.py`, `tiga2.py`)
Sistem pembuat keputusan otomatis untuk menyetujui atau menolak retur barang belanjaan:
* `tiga1.py`: Validasi standar berdasarkan ketersediaan bukti pembelian, kondisi kerusakan barang, dan batas waktu maksimal 7 hari setelah pembelian.
* `tiga2.py`: Pengembangan logika retur yang dinamis, di mana batas waktu maksimal pengembalian disesuaikan berdasarkan kategori jenis barang (contoh: barang elektronik mendapatkan kompensasi waktu lebih lama).
