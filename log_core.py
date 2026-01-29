import os
import time
import re
import csv
import json
from datetime import datetime

class LogAnalyzer:
    def __init__(self, config_file='rules.json'):
        self.config = self.load_config(config_file)
        self.detected_logs = []

    def load_config(self, path):
        """Konfigürasyon dosyasını yükler."""
        try:
            with open(path, 'r') as f:
                return json.load(f)
        except FileNotFoundError:
            print(f"HATA: {path} dosyası bulunamadı!")
            return {"files": [], "patterns": []}

    def check_line(self, line, source_file):
        """Tek bir satırı kurallara göre kontrol eder."""
        for rule in self.config['patterns']:
            # Büyük/küçük harf duyarsız arama (re.IGNORECASE)
            if re.search(rule['regex'], line, re.IGNORECASE):
                log_entry = {
                    "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                    "file": source_file,
                    "rule_name": rule['name'],
                    "severity": rule['severity'],
                    "content": line.strip()[:100]  # Çok uzun satırları kırp
                }
                return log_entry
        return None

    def analyze_static(self):
        """Mevcut dosyaları baştan sona okur (Analiz Modu)."""
        print("\n--- Statik Analiz Başlıyor ---")
        self.detected_logs = [] # Listeyi temizle
        
        for file_path in self.config['files']:
            if not os.path.exists(file_path):
                print(f"[UYARI] Dosya bulunamadı: {file_path}")
                continue

            print(f"İnceleniyor: {file_path}")
            try:
                with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                    for line in f:
                        result = self.check_line(line, file_path)
                        if result:
                            self.detected_logs.append(result)
            except PermissionError:
                print(f"[HATA] Erişim reddedildi: {file_path}")

        print(f"Analiz bitti. Toplam tespit: {len(self.detected_logs)}")

    def monitor_realtime(self):
        """Dosyaları canlı izler (Tailing Modu)."""
        print("\n--- Gerçek Zamanlı İzleme (Çıkış için CTRL+C) ---")
        files = {}
        
        # Dosyaları aç ve imleci sona getir (seek end)
        for file_path in self.config['files']:
            try:
                f = open(file_path, 'r', encoding='utf-8', errors='ignore')
                f.seek(0, 2) # Dosyanın sonuna git
                files[file_path] = f
                print(f"İzleniyor: {file_path}")
            except Exception as e:
                print(f"Dosya açılamadı {file_path}: {e}")

        try:
            while True:
                data_found = False
                for file_path, f in files.items():
                    line = f.readline()
                    if line:
                        result = self.check_line(line, file_path)
                        if result:
                            print(f"[{result['severity']}] {result['rule_name']} -> {result['content']}")
                        data_found = True
                
                if not data_found:
                    time.sleep(0.5) # CPU'yu yormamak için bekleme
                    
        except KeyboardInterrupt:
            print("\nİzleme sonlandırıldı.")
        finally:
            for f in files.values():
                f.close()

    def export_csv(self, filename="log_raporu.csv"):
        """Sonuçları CSV'ye aktarır."""
        if not self.detected_logs:
            print("Kaydedilecek veri yok. Önce analiz yapın.")
            return

        keys = self.detected_logs[0].keys()
        try:
            with open(filename, 'w', newline='', encoding='utf-8') as f:
                writer = csv.DictWriter(f, fieldnames=keys)
                writer.writeheader()
                writer.writerows(self.detected_logs)
            print(f"Rapor kaydedildi: {filename}")
        except IOError as e:
            print(f"Dosya yazma hatası: {e}")