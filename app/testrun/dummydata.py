import requests
import random
import time
from datetime import datetime

API_URL = "http://localhost:8000/data/"

def send_sensor_data():
    """Sendet Dummy-Sensordaten an die API"""
    data = {
        
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S.%f")[:-3],
        "temperatur": round(random.uniform(20.0, 25.0), 2),
        "druck": round(random.uniform(1000.0, 1020.0), 2)
    }
    
    try:
        response = requests.post(API_URL, json=data)
        if response.status_code == 200:
            print(f"✅ Daten gesendet: Temp={data['temperatur']}°C, Druck={data['druck']}hPa")
        else:
            print(f"❌ Fehler: {response.status_code} - {response.text}")
    except Exception as e:
        print(f"❌ Verbindungsfehler: {e}")

if __name__ == "__main__":
    print("🚀 Starte Dummy-Datengenerator...")
    print("Sendet alle 2 Sekunden neue Sensordaten")
    print("Drücke Ctrl+C zum Beenden\n")
    
    while True:
        send_sensor_data()
        time.sleep(2)  # Alle 2 Sekunden neue Daten