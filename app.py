from flask import Flask, render_template, request
from knowledge_base import symptoms, user_cf_weights
from inference_engine import calculate_cf

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/konsultasi', methods=['GET', 'POST'])
def konsultasi():
    if request.method == 'POST':
        user_inputs = {}
        # Loop semua gejala dan ambil data input dari form
        for gejala_id in symptoms.keys():
            response = request.form.get(gejala_id)
            if response:
                user_inputs[gejala_id] = response
        
        # Proses perhitungan menggunakan algoritma Certainty Factor
        result = calculate_cf(user_inputs)
        return render_template('hasil.html', result=result)

    # Menampilkan form jika request method GET
    return render_template('konsultasi.html', symptoms=symptoms, options=user_cf_weights.keys())

if __name__ == '__main__':
    app.run(debug=True)
