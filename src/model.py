import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans

def load_and_cluster_data(csv_path='dataset/network_logs.csv'):
    # 1. Membaca file dataset
    df = pd.read_csv(csv_path)
    
    # Kolom numerik yang akan digunakan
    features = ['request_count_per_min', 'payload_size_bytes', 'error_rate']
    X = df[features]
    
    # 2. Melakukan feature scaling agar skalanya seimbang
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)
    
    # 3. Melatih model KMeans dengan n_clusters=3
    kmeans = KMeans(n_clusters=3, random_state=42, n_init=10)
    kmeans.fit(X_scaled)
    
    # 4. Memasukkan hasil label klaster ke dalam dataframe
    df['cluster'] = kmeans.labels_
    
    return df, kmeans, scaler

def get_cluster_summary(df):
    # 5. Menampilkan rata-rata karakteristik dari setiap klaster
    summary = df.groupby('cluster')[['request_count_per_min', 'payload_size_bytes', 'error_rate']].mean()
    summary['count'] = df.groupby('cluster').size()
    return summary

if __name__ == "__main__":
    print("Memproses data dan melatih model KMeans...")
    df, model, scaler = load_and_cluster_data()
    summary = get_cluster_summary(df)
    
    print("\nRingkasan Karakteristik Setiap Klaster (Rata-rata):")
    print(summary)
