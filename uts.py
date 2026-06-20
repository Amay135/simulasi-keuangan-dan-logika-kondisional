pinjaman = 10_000_000
bunga_per_bulan = 0.02         # 2% per bulan
pembayaran_bulanan = 150_000   # user hanya mampu segini
bulan = 0
maks_bulan = 100               # mencegah infinite loop
tunggakan_bunga = 0

while pinjaman > 0 and bulan < maks_bulan:
    bulan += 1
    bunga = pinjaman * bunga_per_bulan
    total_bunga = bunga + tunggakan_bunga

    print(f"\nBulan ke-{bulan}")
    print(f"  Sisa Pinjaman : Rp {pinjaman:,.0f}")
    print(f"  Bunga Bulan Ini : Rp {bunga:,.0f}")
    print(f"  Tunggakan Bunga Sebelumnya : Rp {tunggakan_bunga:,.0f}")
    print(f"  Total Bunga Dibayar : Rp {total_bunga:,.0f}")
    print(f"  Pembayaran Bulanan : Rp {pembayaran_bulanan:,.0f}")

    if pembayaran_bulanan >= total_bunga:
        pembayaran_ke_pokok = pembayaran_bulanan - total_bunga
        pinjaman -= pembayaran_ke_pokok
        tunggakan_bunga = 0
        print(f"  Dibayar ke bunga: Rp {total_bunga:,.0f}, ke pokok: Rp {pembayaran_ke_pokok:,.0f}")
    else:
        tunggakan_bunga = total_bunga - pembayaran_bulanan
        print(f"  ⚠️  Pembayaran hanya cukup untuk sebagian bunga.")
        print(f"  Sisa bunga tertunggak: Rp {tunggakan_bunga:,.0f}")

    if pinjaman < 0:
        pinjaman = 0

    print("-" * 40)

if bulan == maks_bulan:
    print("\n❌ Simulasi dihentikan karena melebihi bulan maksimum.")
else:
    print("\n✅ Pinjaman LUNAS dalam", bulan, "bulan!")
