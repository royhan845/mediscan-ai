from flask import Flask, render_template, request
import pandas as pd
import joblib
import time

app = Flask(__name__)

# Memuat model dan scaler saat aplikasi berjalan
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

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/predict')
def predict():
    return render_template('predict.html')

@app.route('/result', methods=['POST'])
def result():
    if request.method == 'POST':
        # Menangkap pilihan model
        selected_model_key = request.form['model_choice']
        model_aktif = models_dict[selected_model_key]
        nama_model_aktif = model_names[selected_model_key]

        # Menangkap data form pasien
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

        # Mengubah data menjadi DataFrame
        input_data = pd.DataFrame([[
            age, sex, cp, trestbps, chol, fbs, restecg, thalach, exang, oldpeak, slope, ca, thal
        ]], columns=['age', 'sex', 'cp', 'trestbps', 'chol', 'fbs', 'restecg', 'thalach', 'exang', 'oldpeak', 'slope', 'ca', 'thal'])

        # 1. Prapemrosesan: Scaling untuk kolom numerik
        kolom_numerik = ['age', 'trestbps', 'chol', 'thalach', 'oldpeak']
        input_data[kolom_numerik] = scaler.transform(input_data[kolom_numerik])
        
        # 2. Prapemrosesan: One-Hot Encoding untuk kolom kategorik
        kolom_kategorik = ['cp', 'restecg', 'slope', 'ca', 'thal']
        input_data = pd.get_dummies(input_data, columns=kolom_kategorik)
        
        # 3. Prapemrosesan: Menyamakan struktur kolom dengan model AI
        input_data = input_data.reindex(columns=model_aktif.feature_names_in_, fill_value=0)

        time.sleep(1.5) 

        # Prediksi AI
        prediction = model_aktif.predict(input_data)[0]
        probability = model_aktif.predict_proba(input_data)[0][1]

        # Mengirim hasil ke file result.html
        return render_template('result.html', 
                               prediction=prediction, 
                               probability=probability,
                               model_name=nama_model_aktif)

if __name__ == '__main__':
    app.run(debug=True)