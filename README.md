Markdown
# Log Analiz Projesi

## Proje Hakkında
Bu proje, sistem loglarını analiz etmek ve raporlamak için geliştirilmiştir.

## Kurulum ve Çalıştırma (DOCKER)

Projeyi Docker ile çalıştırmak için terminali bu dizinde açıp aşağıdaki komutları sırasıyla uygulayınız:

1. **İmajı Oluşturma (Build):**

   docker build -t log-analyzer .

Projeyi Çalıştırma (Run): Log dosyalarının bulunduğu dizini /var/log yoluna bağlayarak çalıştırın, Linux/Mac için:

docker run -it -v /var/log:/var/log log-analyzer
Windows (PowerShell) için: (Test etmek için proje dizininde içinde log dosyaları olan 'logs' adında bir klasör olduğunu varsayarsak)

docker run -it -v ${PWD}/logs:/var/log log-analyzer