# Base image olarak Python 3.9 slim versiyonunu kullan
FROM python:3.9-slim

# Çalışma dizinini ayarla
WORKDIR /app

# Gerekli dosyaları kopyala
COPY requirements.txt .
COPY *.py .
COPY rules.json .

# Bağımlılıkları yükle (Bu projede sadece standart kütüphane kullandık ama usulen ekliyoruz)
RUN pip install --no-cache-dir -r requirements.txt

# Log dizinleri için volume noktası oluştur (Opsiyonel ama iyi pratik)
VOLUME /var/log

# Uygulamayı başlat
CMD ["python", "main.py"]