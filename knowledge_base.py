# knowledge_base.py

# Daftar 15 Gejala (Symptoms)
symptoms = {
    "G01": "Sulit berkonsentrasi dalam belajar atau perkuliahan",
    "G02": "Mudah marah, tersinggung, atau sensitif",
    "G03": "Sering sakit kepala, pusing, atau tegang pada tengkuk",
    "G04": "Perubahan nafsu makan (menurun atau makan berlebihan)",
    "G05": "Sering menunda-nunda pekerjaan (prokrastinasi ekstrem)",
    
    "G06": "Sering merasa cemas atau khawatir berlebihan",
    "G07": "Kelelahan fisik yang terus-menerus meski sudah istirahat",
    "G08": "Merasa sangat tertekan dengan tenggat waktu tugas kuliah",
    "G09": "Jantung sering berdebar cepat tanpa alasan fisik yang jelas",
    "G10": "Sulit bersantai atau selalu merasa tegang",
    
    "G11": "Gangguan tidur kronis (insomnia parah atau tidur terus-menerus)",
    "G12": "Kehilangan minat total pada aktivitas akademik maupun hobi",
    "G13": "Merasa putus asa, tidak berharga, atau gagal",
    "G14": "Menarik diri dari lingkungan sosial dan teman-teman",
    "G15": "Memiliki pemikiran untuk menyerah pada hidup atau menyakiti diri sendiri"
}

# Daftar 15 Aturan (Rules) dan Nilai Certainty Factor (CF) Pakar
# Format: { "Rule_ID": {"gejala": "ID_Gejala", "tingkat_stres": "Hasil", "cf_pakar": Nilai_CF} }
rules = {
    # 5 Gejala mengarah ke Stres Ringan
    "R01": {"gejala": "G01", "tingkat_stres": "Ringan", "cf_pakar": 0.4},
    "R02": {"gejala": "G02", "tingkat_stres": "Ringan", "cf_pakar": 0.5},
    "R03": {"gejala": "G03", "tingkat_stres": "Ringan", "cf_pakar": 0.4},
    "R04": {"gejala": "G04", "tingkat_stres": "Ringan", "cf_pakar": 0.5},
    "R05": {"gejala": "G05", "tingkat_stres": "Ringan", "cf_pakar": 0.6},
    
    # 5 Gejala mengarah ke Stres Sedang
    "R06": {"gejala": "G06", "tingkat_stres": "Sedang", "cf_pakar": 0.7},
    "R07": {"gejala": "G07", "tingkat_stres": "Sedang", "cf_pakar": 0.6},
    "R08": {"gejala": "G08", "tingkat_stres": "Sedang", "cf_pakar": 0.8},
    "R09": {"gejala": "G09", "tingkat_stres": "Sedang", "cf_pakar": 0.6},
    "R10": {"gejala": "G10", "tingkat_stres": "Sedang", "cf_pakar": 0.7},
    
    # 5 Gejala mengarah ke Stres Berat
    "R11": {"gejala": "G11", "tingkat_stres": "Berat", "cf_pakar": 0.8},
    "R12": {"gejala": "G12", "tingkat_stres": "Berat", "cf_pakar": 0.8},
    "R13": {"gejala": "G13", "tingkat_stres": "Berat", "cf_pakar": 0.9},
    "R14": {"gejala": "G14", "tingkat_stres": "Berat", "cf_pakar": 0.8},
    "R15": {"gejala": "G15", "tingkat_stres": "Berat", "cf_pakar": 1.0}
}

# Bobot Keyakinan User (User Input Options)
# Ini akan digunakan di frontend untuk memberikan bobot CF User
user_cf_weights = {
    "Sangat Yakin": 1.0,
    "Yakin": 0.8,
    "Cukup Yakin": 0.6,
    "Kurang Yakin": 0.4,
    "Tidak Yakin": 0.2,
    "Tidak Mengalami": 0.0
}
