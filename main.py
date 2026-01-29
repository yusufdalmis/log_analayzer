from log_core import LogAnalyzer
import sys

def main_menu():
    analyzer = LogAnalyzer()
    
    while True:
        print("\n" + "="*30)
        print(" LOG ANALİZ SİSTEMİ ")
        print("="*30)
        print("1. Dosya Bazlı Analiz Başlat")
        print("2. Gerçek Zamanlı İzleme (Tail)")
        print("3. Raporu CSV Olarak Kaydet")
        print("4. Çıkış")
        
        choice = input("\nSeçiminiz (1-4): ")
        
        if choice == '1':
            analyzer.analyze_static()
            # Sonuçların özetini göster
            for log in analyzer.detected_logs[:5]: # İlk 5 tanesini göster
                print(f"- {log['rule_name']}: {log['content']}")
            if len(analyzer.detected_logs) > 5:
                print(f"... ve {len(analyzer.detected_logs)-5} kayıt daha.")
                
        elif choice == '2':
            analyzer.monitor_realtime()
            
        elif choice == '3':
            analyzer.export_csv()
            
        elif choice == '4':
            print("Programdan çıkılıyor...")
            sys.exit()
        else:
            print("Geçersiz seçim, tekrar deneyin.")

if __name__ == "__main__":
    main_menu()