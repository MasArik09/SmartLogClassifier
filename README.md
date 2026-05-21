# Smart Log Classifier

![Antigravity](https://img.shields.io/badge/Developed%20with-Antigravity%20v2.0.1-blueviolet)
![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![Machine Learning](https://img.shields.io/badge/ML-KMeans%20Clustering-green)

Proyek ini adalah sistem klasifikasi log cerdas menggunakan **Unsupervised Machine Learning (KMeans Clustering)** dan **Pandas** untuk secara otomatis mendeteksi pola anomali dari lalu lintas jaringan.

## 🚀 Alur Kerja KMeans Clustering

Sistem ini bekerja dengan cara:
1. **Data Ingestion**: Membaca dataset log jaringan (`network_logs.csv`) yang mencakup `timestamp`, `ip_address`, `request_count_per_min`, `payload_size_bytes`, dan `error_rate`.
2. **Preprocessing**: Melakukan standarisasi (*Scaling*) menggunakan `StandardScaler` pada fitur numerik agar tidak ada dominasi nilai dalam perhitungan jarak algoritma KMeans.
3. **Clustering**: Memisahkan dan mengelompokkan data ke dalam tiga klaster (`n_clusters=3`) berdasarkan kedekatan karakteristik tiap baris datanya.
4. **Intelligent Labeling**: Menganalisis profil setiap klaster secara dinamis (menggunakan kombinasi perhitungan error rate dan payload) untuk memberikan label otomatis:
   - ✅ **Trafik Normal**: Pola lalu lintas pengguna manusia standar.
   - 🤖 **Aktivitas Bot/Scraper**: Pola request yang konstan, repetitif, dan tidak memicu error server.
   - 🚨 **Potensi Ancaman/Anomali Security**: Lonjakan request yang sangat tinggi, ukuran payload masif, dan menghasilkan angka error rate yang besar.

## 🛠️ Instalasi & Cara Penggunaan

1. **Clone Repository**
   ```bash
   git clone https://github.com/MasArik09/SmartLogClassifier.git
   cd SmartLogClassifier
   ```

2. **Instalasi Dependensi**
   Pastikan Anda sudah menginstal Python dan PIP. Jalankan perintah berikut untuk menginstal Pandas, NumPy, dan Scikit-Learn:
   ```bash
   pip install -r requirements.txt
   ```

3. **Generate Dataset Simulasi (Bila Belum Ada)**
   Apabila folder dataset masih kosong, jalankan script generator log berikut:
   ```bash
   python generate_dataset.py
   ```

4. **Jalankan Aplikasi Utama**
   ```bash
   python main.py
   ```
   *Lihatlah ringkasan klasterisasi dan kesimpulan anomali langsung di terminal Anda!*
