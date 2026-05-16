from flask import Flask, render_template, request
import pandas as pd
import joblib

# Import Library NLP Sastrawi
from Sastrawi.Stemmer.StemmerFactory import StemmerFactory
from Sastrawi.StopWordRemover.StopWordRemoverFactory import StopWordRemoverFactory

app = Flask(__name__)

# Memuat model ML tabular
try:
    models_dict = {
        "svm": joblib.load('model/svm_model.pkl'),
        "rf": joblib.load('model/rf_model.pkl'),
        "lr": joblib.load('model/lr_model.pkl'),
        "knn": joblib.load('model/knn_model.pkl')
    }
    model_names = {
        "svm": "Support Vector Machine",
        "rf": "Random Forest",
        "lr": "Regresi Logistik",
        "knn": "K-Nearest Neighbors"
    }
    scaler = joblib.load('model/scaler.pkl')
except Exception as e:
    print(f"Error memuat model: {e}")

# Inisialisasi Mesin NLP Sastrawi
stemmer = StemmerFactory().create_stemmer()
stopword_remover = StopWordRemoverFactory().create_stop_word_remover()

def analisis_keluhan_nlp(teks):
    if not teks or teks.strip() == "":
        return "Tidak ada data teks", "Tidak ada keluhan yang diproses."
    
    # 1. Case Folding
    teks_lower = teks.lower()
    
    # 2. Stopword Removal
    teks_stopword = stopword_remover.remove(teks_lower)
    
    # 3. Stemming (Mengembalikan ke kata dasar)
    teks_bersih = stemmer.stem(teks_stopword)
    
    # 4. Kamus Kata Dasar Gejala
    kamus_gejala = {
        "Nyeri Dada": ["nyeri", "sakit", "tekan", "tusuk", "panas"],
        "Sesak Napas": ["sesak", "engap", "napas", "megap"],
        "Palpitasi": ["debar", "kencang", "cepat", "deg"],
        "Fatigue": ["lemas", "lelah", "capek", "pingsan", "keringat"]
    }
    
    gejala_terdeteksi = []
    for gejala, sinonim_list in kamus_gejala.items():
        for sinonim in sinonim_list:
            if sinonim in teks_bersih:
                gejala_terdeteksi.append(gejala)
                break
                
    # 5. Output Format
    log_nlp = f"Teks terproses (Stemmed): '{teks_bersih}'"
    if gejala_terdeteksi:
        hasil_nlp = f"Mendeteksi {len(gejala_terdeteksi)} indikasi klinis ({', '.join(gejala_terdeteksi)})"
    else:
        hasil_nlp = "Tidak mendeteksi anomali kata kunci spesifik."
        
    return log_nlp, hasil_nlp

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/predict')
def predict():
    return render_template('predict.html')

@app.route('/result', methods=['POST'])
def result():
    if request.method == 'POST':
        selected_model_key = request.form['model_choice']
        model_aktif = models_dict[selected_model_key]
        nama_model_aktif = model_names[selected_model_key]

        # Menangkap data form tabular
        age = float(request.form['age'])
        sex = int(request.form['sex'])
        cp = int(request.form['cp'])
        trestbps = float(request.form['trestbps'])
        chol = float(request.form['chol'])
        fbs = int(request.form['fbs'])
        restecg = int(request.form['restecg'])
        thalach = float(request.form['thalach'])
        exang = int(request.form['exang'])
        oldpeak = float(request.form['oldpeak'])
        slope = int(request.form['slope'])
        ca = int(request.form['ca'])
        thal = int(request.form['thal'])

        # Menangkap & memproses NLP Keluhan
        keluhan_teks = request.form.get('keluhan_teks', '')
        log_nlp, hasil_nlp = analisis_keluhan_nlp(keluhan_teks)

        # Preprocessing Tabular
        input_data = pd.DataFrame([[
            age, sex, cp, trestbps, chol, fbs, restecg, thalach, exang, oldpeak, slope, ca, thal
        ]], columns=['age', 'sex', 'cp', 'trestbps', 'chol', 'fbs', 'restecg', 'thalach', 'exang', 'oldpeak', 'slope', 'ca', 'thal'])

        kolom_numerik = ['age', 'trestbps', 'chol', 'thalach', 'oldpeak']
        input_data[kolom_numerik] = scaler.transform(input_data[kolom_numerik])
        
        kolom_kategorik = ['cp', 'restecg', 'slope', 'ca', 'thal']
        input_data = pd.get_dummies(input_data, columns=kolom_kategorik)
        input_data = input_data.reindex(columns=model_aktif.feature_names_in_, fill_value=0)

        # Prediksi AI
        prediction = model_aktif.predict(input_data)[0]
        probability = model_aktif.predict_proba(input_data)[0][1]

        # --- FITUR BARU: Generator Kesimpulan & Rekomendasi Dinamis ---
        rekomendasi_list = []
        
        # Variabel untuk mengecek apakah ada gejala yang tertangkap oleh NLP Sastrawi
        ada_gejala_teks = "Mendeteksi" in hasil_nlp

        if prediction == 1:
            rekomendasi_list.append("Segera jadwalkan konsultasi dengan dokter spesialis jantung (Kardiolog).")
            
            if chol > 200:
                rekomendasi_list.append(f"Kadar kolesterol Anda ({int(chol)} mg/dl) berada di atas batas normal. Kurangi konsumsi makanan berlemak tinggi.")
            if trestbps > 130:
                rekomendasi_list.append(f"Tekanan darah Anda ({int(trestbps)} mmHg) tergolong tinggi. Batasi asupan garam (sodium).")
            if fbs == 1:
                rekomendasi_list.append("Gula darah puasa Anda terdeteksi > 120 mg/dl. Kurangi asupan gula dan karbohidrat sederhana.")
            if ada_gejala_teks or cp < 3:
                rekomendasi_list.append("Terdapat keluhan fisik yang signifikan. Hindari aktivitas fisik atau olahraga berat untuk sementara waktu.")
        else:
            # --- BAGIAN YANG DIPERBAIKI ---
            if ada_gejala_teks:
                rekomendasi_list.append("⚠️ PERHATIAN: Meskipun parameter angka (lab/sensor) Anda tergolong AMAN, sistem NLP mendeteksi keluhan fisik serius dari teks Anda. Jangan abaikan rasa sakit tersebut dan segera periksa ke klinik terdekat.")
            else:
                rekomendasi_list.append("Pertahankan pola hidup sehat Anda saat ini.")
            
            # Beri peringatan ringan jika ada angka yang mepet batas atas
            if chol > 200:
                rekomendasi_list.append(f"Catatan: Kolesterol Anda sedikit tinggi ({int(chol)} mg/dl). Perbanyak konsumsi serat dari buah dan sayur.")
            if trestbps > 130:
                rekomendasi_list.append(f"Catatan: Tekanan darah sedikit di atas ideal ({int(trestbps)} mmHg). Pantau secara berkala.")
            
            # Hanya suruh olahraga kalau pasien tidak mengeluh sesak/nyeri
            if not ada_gejala_teks:
                rekomendasi_list.append("Lakukan olahraga kardio ringan secara rutin minimal 30 menit sehari.")

        return render_template('result.html', 
                               prediction=prediction, 
                               probability=probability,
                               model_name=nama_model_aktif,
                               log_nlp=log_nlp,
                               hasil_nlp=hasil_nlp,
                               rekomendasi=rekomendasi_list)

if __name__ == '__main__':
    app.run(debug=True)