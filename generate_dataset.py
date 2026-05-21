import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta

def generate_data(num_rows=1000):
    np.random.seed(42)
    random.seed(42)
    
    data = []
    start_time = datetime(2026, 5, 21, 10, 0, 0)
    
    for i in range(num_rows):
        timestamp = start_time + timedelta(minutes=i)
        
        # IP address generation
        ip_parts = [str(random.randint(1, 255)) for _ in range(4)]
        ip_address = ".".join(ip_parts)
        
        # Determine pattern: 70% normal, 15% bot, 15% attack
        pattern_type = np.random.choice(['normal', 'bot', 'attack'], p=[0.7, 0.15, 0.15])
        
        if pattern_type == 'normal':
            request_count = int(np.random.normal(50, 10)) # normal request count
            payload_size = int(np.random.normal(5000, 1500)) # variable payload size
            error_rate = np.random.uniform(0.0, 0.05) # low error rate
        elif pattern_type == 'bot':
            request_count = int(np.random.uniform(10, 30)) # moderate request count
            payload_size = 1024 # uniform/constant payload size
            error_rate = np.random.uniform(0.0, 0.02) # low error rate
        else: # attack
            request_count = int(np.random.normal(1000, 200)) # very high request count
            payload_size = int(np.random.normal(10000, 2000)) # larger/variable payload
            error_rate = np.random.uniform(0.5, 1.0) # high error rate
            
        # Bound values to valid ranges
        request_count = max(1, request_count)
        payload_size = max(100, payload_size)
        error_rate = np.clip(error_rate, 0.0, 1.0)
        
        data.append({
            'timestamp': timestamp,
            'ip_address': ip_address,
            'request_count_per_min': request_count,
            'payload_size_bytes': payload_size,
            'error_rate': round(error_rate, 4)
        })
        
    df = pd.DataFrame(data)
    # Save the dataframe to the dataset directory
    df.to_csv('dataset/network_logs.csv', index=False)
    print(f"Dataset of {num_rows} records successfully generated at dataset/network_logs.csv")

if __name__ == "__main__":
    generate_data(1000)
