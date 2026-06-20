def proses_pengembalian(barang_rusak, ada_bukti, hari_setelah_pembelian, jenis_barang):
    # Atur waktu maksimal pengembalian berdasarkan jenis barang
    if jenis_barang == "elektronik":
        batas_hari = 14
    else:
        batas_hari = 7

    if not ada_bukti:
        return "Pengembalian ditolak: Tidak ada bukti pembelian."
    
    if barang_rusak:
        return "Pengembalian diterima: Barang rusak dan ada bukti pembelian."
    
    elif hari_setelah_pembelian <= batas_hari:
        return f"Pengembalian diterima: Barang tidak rusak, tapi masih dalam {batas_hari} hari untuk jenis {jenis_barang}."
    
    else:
        return f"Pengembalian ditolak: Lewat dari batas {batas_hari} hari untuk jenis {jenis_barang}."

print(proses_pengembalian(False, True, 10, "elektronik"))
# Output: Pengembalian diterima: Barang tidak rusak, tapi masih dalam 14 hari untuk jenis elektronik.
