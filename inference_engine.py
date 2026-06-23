# inference_engine.py
from knowledge_base import rules, user_cf_weights

def calculate_cf(user_inputs):
    """
    Menghitung tingkat stres berdasarkan input user menggunakan algoritma Certainty Factor.
    
    :param user_inputs: Dictionary dengan key ID Gejala (contoh: "G01") dan value bobot dari user (contoh: "Cukup Yakin")
    :return: Dictionary berisi hasil diagnosa (Ringan, Sedang, Berat) dan persentase kepastian tertinggi.
    """
    
    # 1. Forward Chaining: Mengumpulkan CF_HE (Hypothesis-Evidence) untuk setiap kategori stres
    # Berdasarkan gejala yang dicocokkan dengan basis aturan
    category_cf = {
        "Ringan": [],
        "Sedang": [],
        "Berat": []
    }
    
    for rule_id, rule_data in rules.items():
        gejala_id = rule_data["gejala"]
        tingkat_stres = rule_data["tingkat_stres"]
        cf_pakar = rule_data["cf_pakar"]
        
        # Jika user memilih gejala tersebut
        if gejala_id in user_inputs:
            user_weight_label = user_inputs[gejala_id]
            cf_user = user_cf_weights.get(user_weight_label, 0.0)
            
            # Jika user memilih setidaknya "Tidak Yakin" atau lebih
            if cf_user > 0:
                # Menghitung CF_HE = CF_Pakar * CF_User
                cf_he = cf_pakar * cf_user
                category_cf[tingkat_stres].append(cf_he)
                
    # 2. CF Combine: Menggabungkan nilai CF untuk setiap kategori stres
    final_cf = {}
    
    for stres_level, cf_list in category_cf.items():
        if not cf_list:
            final_cf[stres_level] = 0.0
            continue
            
        # Algoritma perhitungan penggabungan Certainty Factor
        # CF_Combine = CF1 + CF2 * (1 - CF1)
        cf_combine = cf_list[0]
        for i in range(1, len(cf_list)):
            cf_combine = cf_combine + cf_list[i] * (1 - cf_combine)
            
        final_cf[stres_level] = cf_combine
        
    # 3. Menentukan kesimpulan akhir (Tingkat stres dengan CF tertinggi)
    diagnosis = "Tidak Ada"
    max_cf = 0.0
    
    for stres_level, cf_value in final_cf.items():
        if cf_value > max_cf:
            max_cf = cf_value
            diagnosis = stres_level
            
    # Mengubah ke format persentase
    percentage = round(max_cf * 100, 2)
    
    # Mendapatkan rekomendasi dinamis
    recommendation = get_recommendation(diagnosis)
    
    return {
        "diagnosis": diagnosis,
        "percentage": percentage,
        "details": final_cf,  # Menyimpan perhitungan mentah jika dibutuhkan di frontend
        "recommendation": recommendation
    }

def get_recommendation(diagnosis):
    """
    Fungsi untuk memberikan rekomendasi penanganan berdasarkan diagnosis.
    """
    if diagnosis == "Ringan":
        return "Tingkat stres Anda tergolong Ringan. Cobalah untuk meluangkan waktu bersantai, mengatur jadwal belajar dengan lebih baik, dan melakukan hobi yang Anda senangi agar pikiran kembali segar."
    elif diagnosis == "Sedang":
        return "Tingkat stres Anda tergolong Sedang. Sangat disarankan untuk mulai berolahraga ringan, mempraktekkan teknik relaksasi seperti pernapasan dalam atau meditasi, dan bicarakan keluh kesah Anda dengan teman terdekat."
    elif diagnosis == "Berat":
        return "Tingkat stres Anda tergolong Berat. Jangan ragu untuk mencari bantuan. Segera hubungi layanan konseling kampus atau psikolog profesional untuk mendapatkan pendampingan dan penanganan yang tepat."
    else:
        return "Anda tampaknya tidak mengalami gejala stres yang signifikan berdasarkan jawaban Anda. Tetap pertahankan keseimbangan hidup dan jaga kesehatan fisik serta mental Anda!"
