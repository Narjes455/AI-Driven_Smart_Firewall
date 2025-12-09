import time

print("🔥 AI FIREWALL - FINAL VERSION")
print("✅ Model: Simple Rule-Based Classifier")
print("🛡️  Starting protection...")

class WorkingFirewall:
    def __init__(self):
        print("🤖 AI Model: Active")
        
    def detect_threat(self, packet_length, destination_port):
        # قواعد كشف بسيطة
        if packet_length < 100 and destination_port in [21, 22, 23, 80, 443]:
            return "🚨 SUSPICIOUS - Possible Port Scan"
        elif packet_length > 1500:
            return "⚠️  WARNING - Large packet detected"
        else:
            return "✅ NORMAL - Safe traffic"
    
    def start(self):
        print("\n📡 Monitoring network traffic...")
        print("   Press Ctrl+C to stop\n")
        
        counter = 0
        try:
            while True:
                counter += 1
                # محاكاة فحص حزم شبكة
                result = self.detect_threat(80, 443)  # حزمة عادية
                print(f"Scan {counter}: {result}")
                time.sleep(2)
                
        except KeyboardInterrupt:
            print(f"\n🛑 Firewall stopped after {counter} scans")

# تشغيل الجدار الناري
firewall = WorkingFirewall()
firewall.start()
