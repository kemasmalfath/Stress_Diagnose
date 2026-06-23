# 🧠 Stress Diagnosis Expert System

![Hand-Drawn Theme](https://img.shields.io/badge/UI_Theme-Hand--Drawn_Sketch-F4F1EA?style=for-the-badge)
![Flask](https://img.shields.io/badge/Flask-000000?style=for-the-badge&logo=flask&logoColor=white)
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Vercel](https://img.shields.io/badge/Vercel-000000?style=for-the-badge&logo=vercel&logoColor=white)

**Stress Diagnosis Expert System** adalah sebuah aplikasi web berbasis Sistem Pakar yang dirancang untuk mendiagnosa tingkat stres pada mahasiswa. Aplikasi ini meniru cara berpikir pakar psikologi dalam menarik kesimpulan berdasarkan gejala-gejala yang diinputkan oleh pengguna.

🌐 **Live Demo:** [https://stress-diagnose.vercel.app/](https://stress-diagnose.vercel.app/)

---

## ✨ Fitur Utama

- **Algoritma Pakar:** Menggunakan kombinasi metode **Forward Chaining** untuk melacak rentetan gejala dan **Certainty Factor (CF)** untuk menghitung tingkat persentase kepastian (akurasi) diagnosa.
- **UI/UX Kasual & Unik:** Mengusung desain *Hand-Drawn Sketch-Note* (gaya buku catatan) yang menenangkan, tidak kaku, dan sangat *relatable* untuk audiens mahasiswa.
- **Rekomendasi Dinamis:** Tidak hanya memberikan diagnosa (Ringan, Sedang, atau Berat), sistem juga akan memberikan rekomendasi tindakan atau penanganan berdasarkan hasil kepastian.
- **Super Cepat:** Dibangun menggunakan *micro-framework* Flask dan berjalan di arsitektur *Serverless* Vercel.

## 🛠️ Tech Stack

- **Backend:** Python 3, Flask
- **Frontend:** HTML5, CSS3 (Custom Hand-Drawn Design System), Bootstrap 5, Lucide Icons
- **Deployment:** Vercel (Python Serverless Runtime)

## 🧮 Cara Kerja Logika Inferensi

Aplikasi ini menggunakan **15 basis aturan (Knowledge Base)** yang dipetakan oleh pakar.
1. **Forward Chaining:** Mengumpulkan fakta dari pengguna (gejala yang dialami) lalu memicu *rules* yang cocok untuk mendapatkan konklusi awal.
2. **Certainty Factor (Metode Kepastian):** 
   - Sistem akan mengalikan **CF Pakar** (bobot validitas gejala) dengan **CF User** (tingkat keyakinan user dari form).
   - Nilai dari berbagai gejala yang mengarah pada kesimpulan stres yang sama akan digabungkan menggunakan rumus *CF Combine* secara matematis untuk mendapatkan satu persentase kepastian akhir.

## 🚀 Menjalankan Secara Lokal

Jika Anda ingin mencoba, memodifikasi, atau mengembangkan lebih lanjut project ini di komputer Anda:

```bash
# 1. Clone repository
git clone https://github.com/kemasmalfath/Stress_Diagnose.git
cd Stress_Diagnose

# 2. Instal dependensi (Pastikan Python sudah terinstal)
pip install -r requirements.txt

# 3. Jalankan server lokal Flask
python app.py
```
Aplikasi akan langsung bisa diakses di browser Anda pada alamat `http://127.0.0.1:5000/`.

---

*Dibuat untuk membantu menyadarkan pentingnya kesehatan mental di lingkungan akademik.* ☕📝
