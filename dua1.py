def klasifikasi_kondisi(suhu, kelembaban):
    if suhu < 30:
        if kelembaban > 60:
            return "Aman"
        else:
            return "Waspada"
    elif 30 <= suhu <= 40:
        if 40 < kelembaban <= 60:
            return "Waspada"
        elif kelembaban <= 40:
            return "Bahaya"
        else:
            return "Aman"
    elif 40 < suhu <= 50:
        if kelembaban < 20:
            return "Darurat"
        else:
            return "Bahaya"
    elif suhu > 50:
        return "Darurat"
    else:
        return "Data tidak valid"

# Contoh pemakaian
suhu = 49
kelembaban = 50
status = klasifikasi_kondisi(suhu, kelembaban)
print(f"Status: {status}")
