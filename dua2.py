status_lookup = [
    {"cond": lambda s, k: s < 30 and k > 60, "status": "Aman"},
    {"cond": lambda s, k: 30 <= s <= 40 and 40 < k <= 60, "status": "Waspada"},
    {"cond": lambda s, k: 40 < s <= 50 or 20 <= k <= 40, "status": "Bahaya"},
    {"cond": lambda s, k: s > 50 or k < 20, "status": "Darurat"},
]

def deteksi_status(suhu, kelembaban):
    for rule in status_lookup:
        if rule["cond"](suhu, kelembaban):
            return rule["status"]
    return "Tidak diketahui"
