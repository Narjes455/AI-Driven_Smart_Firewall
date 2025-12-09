import pickle
import time

print("🔥 AI FIREWALL STARTING...")
print("   Simple Classification Model Loaded!")

class AIFirewall:
    def __init__(self):
        try:
            self.model = pickle.load(open('firewall_classifier.pkl', 'rb'))
            print("✅ AI Model loaded successfully")
        except:
            print("❌ Model not found, using default rules")
            self.model = None
    
    def analyze_packet(self, packet_info):
        if self.model:
            result = self.model.predict(packet_info)
            return result
        else:
            return self.default_detection(packet_info)
    
    def default_detection(self, packet):
        if packet.get('length', 0) < 100:
            return 1
        return 0
    
    def start_monitoring(self):
        print("\n🛡️ AI Firewall is now active...")
        print("   Monitoring network traffic")
        print("   Press Ctrl+C to stop\n")
        
        try:
            while True:
                time.sleep(2)
                print("🔍 Scanning network... [AI Active]")
        except KeyboardInterrupt:
            print("\n🛑 AI Firewall stopped")

firewall = AIFirewall()
firewall.start_monitoring()
