def buat_lookup_table():
    lookup = {}
    for suhu in range(10, 51):  # Contoh rentang suhu
        for kelembaban in range(0, 101, 5): # Contoh rentang kelembaban dengan interval 5
            if suhu < 30:
                if kelembaban > 70:
                    lookup[(suhu, kelembaban)] = "Aman"
                else:
                    lookup[(suhu, kelembaban)] = "Waspada"
            elif 30 <= suhu < 35:
                if kelembaban > 60:
                    lookup[(suhu, kelembaban)] = "Waspada"
                else:
                    lookup[(suhu, kelembaban)] = "Bahaya"
            elif 35 <= suhu < 40:
                if kelembaban > 50:
                    lookup[(suhu, kelembaban)] = "Bahaya"
                else:
                    lookup[(suhu, kelembaban)] = "Darurat"
            else:
                lookup[(suhu, kelembaban)] = "Darurat"
    return lookup

lookup_table = buat_lookup_table()

def deteksi_bahaya_cepat(suhu, kelembaban, lookup):
    # Pembulatan atau penyesuaian nilai input ke kunci lookup table
    suhu_key = int(suhu)
    kelembaban_key = int(round(kelembaban / 5) * 5) # Pembulatan ke kelipatan 5
    return lookup.get((suhu_key, kelembaban_key), "Tidak Diketahui")

# Contoh penggunaan dengan data sensor
data_sensor = [(26.5, 75), (33.1, 58), (38.9, 45), (41.2, 20)]
for suhu, kelembaban in data_sensor:
    kondisi = deteksi_bahaya_cepat(suhu, kelembaban, lookup_table)
    print(f"Suhu: {suhu}°C, Kelembaban: {kelembaban}%, Kondisi: {kondisi}")