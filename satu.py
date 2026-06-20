# Inisialisasi nilai awal
sisa_pinjaman = 10000000      # Total pinjaman
bunga_per_bulan = 0.02        # 2% bunga per bulan
cicilan_pokok = 150000        # Misal: cicilan terlalu kecil
bulan = 1

print("Simulasi Cicilan Pinjaman dengan Bunga Menurun (Dengan Validasi)\n")

while sisa_pinjaman > 0:
    bunga = sisa_pinjaman * bunga_per_bulan

    # Cek apakah cicilan cukup untuk membayar bunga
    if cicilan_pokok < bunga:
        print(f"[ERROR] Cicilan pokok terlalu kecil di bulan {bulan}!")
        print(f"  Bunga bulan ini : Rp {bunga:,.0f}")
        print(f"  Cicilan pokok   : Rp {cicilan_pokok:,.0f}")
        print("  → Cicilan tidak cukup untuk menutupi bunga. Silakan tingkatkan cicilan.")
        break

    total_cicilan = cicilan_pokok + bunga

    print(f"Bulan {bulan}:")
    print(f"  Bunga       : Rp {bunga:,.0f}")
    print(f"  Cicilan     : Rp {total_cicilan:,.0f}")
    print(f"  Sisa Pinjaman Sebelum Bayar: Rp {sisa_pinjaman:,.0f}")

    sisa_pinjaman -= cicilan_pokok
    if sisa_pinjaman < 0:
        sisa_pinjaman = 0  # Jangan negatif

    print(f"  Sisa Pinjaman Setelah Bayar : Rp {sisa_pinjaman:,.0f}")
    print("-" * 50)

    bulan += 1

if sisa_pinjaman == 0:
    print(f"✅ Pinjaman lunas dalam {bulan - 1} bulan.")
else:
    print(f"❌ Pinjaman belum lunas. Silakan sesuaikan cicilan.")
