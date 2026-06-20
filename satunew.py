# Data awal pinjaman
pinjaman = 10000000  # Rp10.000.000
bunga_awal = 0.05     # 5% per bulan
cicilan_pokok = 1000000  # Rp1.000.000 per bulan

bulan = 1

while pinjaman > 0:
    bunga_bulan_ini = pinjaman * bunga_awal
    total_bayar = cicilan_pokok + bunga_bulan_ini

    
    pinjaman -= cicilan_pokok
    bulan += 1
    
    print(f"Bulan {bulan}")
    print(f"  Sisa Pinjaman: Rp{pinjaman:,.0f}")
    print(f"  Bunga: Rp{bunga_bulan_ini:,.0f}")
    print(f"  Total Bayar: Rp{total_bayar:,.0f}")
    print("-" * 30)