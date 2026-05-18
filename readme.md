# Tugas Pertemuan 11 - Intelligent Service (Microservice)

Sistem microservice terintegrasi ini dibangun menggunakan **Express.js** sebagai API Gateway dan **FastAPI (Python)** sebagai ML Inference Service. Sistem ini mensimulasikan deteksi dini risiko hipotermia berdasarkan data sensor IoT.

## 1. Penjelasan Dataset dan Model
- **Dataset**: Menggunakan *synthetic dataset* berisikan 200 baris data simulasi tanda vital dan metrik lingkungan.
- **Fitur (Input)**: Suhu Lingkungan (°C), Suhu Tubuh (°C), dan Detak Jantung (bpm).
- **Target (Output)**: `0` (Aman) atau `1` (Risiko Hipotermia).
- **Model**: `RandomForestClassifier` dari library `scikit-learn`. Model memprediksi klasifikasi biner berdasarkan ambang batas suhu medis prediktif. Model dilatih dan di-serialize menggunakan `joblib` menjadi `model_hipotermia.pkl`.

## 2. Struktur Direktori Utama
- `/python-ml-service` : Berisi backend cerdas AI/ML menggunakan FastAPI (Port 8000).
- `/express-gateway` : Berisi API Gateway / BFF menggunakan Express.js (Port 3087).

## 3. Cara Instalasi & Menjalankan (Local)

### A. Setup Python ML Service (FastAPI)
1. Buka terminal, masuk ke folder `python-ml-service`.
2. Buat virtual environment: `python -m venv venv`
3. Aktivasi venv: 
   - Windows: `venv\Scripts\activate`
   - Linux/Mac: `source venv/bin/activate`
4. Install dependency: `pip install fastapi uvicorn scikit-learn pandas numpy joblib pydantic`
5. Jalankan server: `uvicorn main:app --host 0.0.0.0 --port 8000`

### B. Setup Express API Gateway
1. Buka tab terminal baru, masuk ke folder `express-gateway`.
2. Install dependency: `npm install express axios`
3. Jalankan gateway: `node index.js`

## 4. Endpoint Testing (Postman)
Kirimkan HTTP POST request ke Gateway Express:
- **URL**: `http://localhost:3087/api/analyze-vitals`
- **Body (JSON)**:
```json
{
  "userId": "pasien_01",
  "sensorData": [15.0, 37.0, 100]
}