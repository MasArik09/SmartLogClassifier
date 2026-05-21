from src.model import load_and_cluster_data, get_cluster_summary

def interpret_clusters(summary):
    print("\n--- Kesimpulan Analisis Keamanan ---")
    
    # Logika cerdas secara dinamis menentukan klaster berdasarkan karakteristiknya:
    # 1. Ancaman/Serangan biasanya memiliki error rate paling tinggi
    attack_cluster = summary['error_rate'].idxmax()
    
    # Sisa klaster untuk dievaluasi
    remaining = summary.drop(attack_cluster)
    
    # 2. Bot/Scraper seringkali memiliki ukuran payload yang konstan/lebih kecil 
    # dibandingkan trafik normal manusia
    bot_cluster = remaining['payload_size_bytes'].idxmin()
    
    # 3. Sisanya adalah Trafik Normal
    normal_cluster = remaining.drop(bot_cluster).index[0]
    
    # Mapping label
    labels = {
        attack_cluster: "[!] Potensi Ancaman/Anomali Security",
        bot_cluster: "[*] Aktivitas Bot/Scraper",
        normal_cluster: "[+] Trafik Normal"
    }
    
    for cluster_id, row in summary.iterrows():
        print(f"Klaster {cluster_id}: {labels[cluster_id]}")
        print(f"  - Rata-rata Request/Min : {row['request_count_per_min']:.2f}")
        print(f"  - Rata-rata Payload     : {row['payload_size_bytes']:.2f} bytes")
        print(f"  - Rata-rata Error Rate  : {row['error_rate']:.2%}")
        print(f"  - Jumlah Log Terdeteksi : {int(row['count'])} logs\n")

def main():
    print("Memulai proses klasifikasi SmartLogClassifier...\n")
    
    try:
        # 1 & 2. Mengimpor dan menjalankan proses clustering
        df, model, scaler = load_and_cluster_data('dataset/network_logs.csv')
        
        # 3. Mendapatkan ringkasan karakteristik
        summary = get_cluster_summary(df)
        
        print("Ringkasan Karakteristik Setiap Klaster (Raw Data):")
        print(summary)
        
        # 4. Memberikan label cerdas pada tiap klaster
        interpret_clusters(summary)
        
    except FileNotFoundError:
        print("Error: File dataset 'dataset/network_logs.csv' tidak ditemukan.")
        print("Pastikan Anda telah men-generate data log terlebih dahulu dengan 'python generate_dataset.py'.")
    except Exception as e:
        print(f"Terjadi kesalahan saat memproses data: {e}")

if __name__ == "__main__":
    main()
