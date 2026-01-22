def analyze_risks(patient):
    current_time = time.time()
    inactivity_duration = (current_time - patient.last_movement_timestamp) / 60 # Dakika cinsinden
    
    status = "YEŞİL (Stabil)"
    recommendations = []

    # 1. Risk: Deri Bütünlüğünde Bozulma Riski (NANDA)
    if inactivity_duration > 120: # 2 saatten fazla hareketsizlik
        status = "SARI (Riskli)"
        recommendations.append("NANDA: Deri Bütünlüğünde Bozulma Riski")
        recommendations.append("NIC Önerisi: Hastaya pozisyon veriniz (Bası yarası önlemi).")
        
        if patient.humidity > 60: # Nem de yüksekse risk artar
            status = "KIRMIZI (Acil)"
            recommendations.append("KRİTİK: Yüksek nem ve hareketsizlik birleşti!")

    # 2. Risk: Anormal Nabız
    if patient.heart_rate > 100 or patient.heart_rate < 50:
        status = "KIRMIZI (Acil)"
        recommendations.append("NANDA: Kardiyak Çıktıda Azalma Riski")
    
    return status, recommendations