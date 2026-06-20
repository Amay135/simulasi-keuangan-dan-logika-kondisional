def proses_pengembalian(barang_rusak, ada_bukti, hari_setelah_pembelian):
    if not ada_bukti:
        return "Pengembalian ditolak: Tidak ada bukti pembelian."
    
    if barang_rusak:
        return "Pengembalian diterima: Barang rusak dan ada bukti pembelian."
    
    elif hari_setelah_pembelian <= 7:
        return "Pengembalian diterima: Barang tidak rusak, tetapi masih dalam 7 hari."
    
    else:
        return "Pengembalian ditolak: Lewat dari 7 hari."

print(proses_pengembalian(barang_rusak=False, ada_bukti=True, hari_setelah_pembelian=5))
# Output: Pengembalian diterima: Barang tidak rusak, tetapi masih dalam 7 hari.



