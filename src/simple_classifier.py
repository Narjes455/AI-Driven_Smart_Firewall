import pandas as pd
import pickle

print("🎯 SIMPLE CLASSIFICATION MODEL FOR FIREWALL")

# Load data
def load_data():
    normal_data = pd.read_csv('normal.csv')
    suspicious_data = pd.read_csv('suspicious.csv')
    
    # Add labels
    normal_data['label'] = 0  # Normal
    suspicious_data['label'] = 1  # Suspicious
    
    # Combine data
    data = pd.concat([normal_data, suspicious_data], ignore_index=True)
    return data

print("📥 Loading data...")
data = load_data()

print(f"📊 Dataset: {len(data)} packets")
print(f"   Normal: {len(data[data['label']==0])}")
print(f"   Suspicious: {len(data[data['label']==1])}")

# Prepare features
def prepare_features(df):
    df = df.copy()
    
    # Convert to numeric
    numeric_columns = ['protocol', 'length', 'ttl', 'sport', 'dport', 'flags']
    for col in numeric_columns:
        df[col] = pd.to_numeric(df[col], errors='coerce').fillna(0).astype(int)
    
    return df

data = prepare_features(data)
print("✅ Data prepared")

# Simple Classifier
class FirewallClassifier:
    def __init__(self):
        self.name = "Simple Rule-Based Classifier"
        
    def train(self, data):
        print("🤖 Training classifier with simple rules...")
        
        # Analyze normal traffic patterns
        normal_data = data[data['label'] == 0]
        suspicious_data = data[data['label'] == 1]
        
        # Learn average values
        self.normal_avg_length = normal_data['length'].mean()
        self.suspicious_avg_length = suspicious_data['length'].mean()
        
        print(f"   Learned - Normal avg length: {self.normal_avg_length:.1f}")
        print(f"   Learned - Suspicious avg length: {self.suspicious_avg_length:.1f}")
    
    def predict(self, packet):
        """Predict if packet is normal (0) or suspicious (1)"""
        try:
            length = int(packet['length'])
            dport = int(packet['dport'])
            flags = int(packet['flags'])
            
            # Simple rule: if packet is very small and targets common ports
            if length < 100 and dport in [21, 22, 23, 80, 443]:
                return 1  # Suspicious
            else:
                return 0  # Normal
                
        except:
            return 0  # Default to normal if error

# Train the model
print("\n🔧 Training the classifier...")
classifier = FirewallClassifier()
classifier.train(data)

# Test the model
print("\n🧪 Testing the classifier...")
test_data = data.sample(frac=0.3, random_state=42)  # 30% for testing

correct = 0
total = len(test_data)

for i, row in test_data.iterrows():
    prediction = classifier.predict(row)
    actual = row['label']
    
    if prediction == actual:
        correct += 1

accuracy = correct / total * 100
print(f"📊 MODEL ACCURACY: {accuracy:.1f}%")

# Save the model
with open('firewall_classifier.pkl', 'wb') as f:
    pickle.dump(classifier, f)

print("💾 Model saved as 'firewall_classifier.pkl'")
print("\n🎯 SIMPLE CLASSIFICATION MODEL TRAINING COMPLETED!")
print("   The model is ready for AI firewall implementation.")
