# 🔧 AI Smart Firewall - Setup and Installation Guide

## 📋 Prerequisites

### Software Requirements:
- **Python 3.8+** (Recommended: 3.11)
- **Git** (for cloning the repository)
- **VirtualBox 7.0+** (for virtual lab recreation)
- **pip** (Python package manager)

### Virtual Machines (Optional for lab recreation):
- pfSense 2.7.2
- Ubuntu Server 22.04 LTS
- Kali Linux 2023.4+

---

## 🚀 Quick Installation

### 1. Clone the Repository
bash
git clone https://github.com/yourusername/AI-Smart-Firewall.git
cd AI-Smart-Firewall


2. Install Python Dependencies

bash
# Using pip
pip install -r config/requirements.txt

# Or using virtual environment (Recommended)
python -m venv venv
source venv/bin/activate  # On Linux/Mac
# On Windows: venv\Scripts\activate
pip install -r config/requirements.txt


3. Run the Project

bash
# Step 1: Convert PCAP to CSV (if you have PCAP files)
python src/pcap_to_csv.py data/normal_traffic.pcap data/normal.csv

# Step 2: Train the ML model
python src/simple_classifier.py

# Step 3: Run the AI firewall
python src/final_firewall.py

# Step 4: Test with working prototype
python src/working_firewall.py


---

🖥️ Virtual Lab Setup (Optional)

Network Configuration:


pfSense (Gateway): 192.168.1.1
Ubuntu Server: 192.168.1.100
Kali Linux: 192.168.1.103
Subnet: 192.168.1.0/24


Steps to Recreate Lab:

1. Import VMs into VirtualBox
2. Create Internal Network: VirtualBox → File → Preferences → Network → Add
3. Configure each VM to use the internal network
4. Set static IPs as shown above
5. Test connectivity with ping commands

---

📁 Project Structure Overview


AI-Smart-Firewall/
├── src/                    # Source code
│   ├── pcap_to_csv.py     # Convert network packets to CSV
│   ├── simple_classifier.py # ML model for traffic classification
│   ├── final_firewall.py  # Main AI firewall implementation
│   └── working_firewall.py # Functional prototype
├── data/                  # Sample datasets
│   ├── normal.csv        # Normal traffic features
│   ├── normal_traffic.pcap # Raw normal packets
│   ├── suspicious.csv    # Suspicious traffic features
│   └── suspicious_traffic.pcap # Raw attack packets
├── docs/                  # Documentation
├── images/               # Network diagrams
└── config/               # Configuration files
    ├── requirements.txt  # Python dependencies
    ├── network_configuration.txt # Lab setup
    └── experiment_steps.md # Methodology


---

🧪 Testing the System

Test 1: Data Conversion

bash
python src/pcap_to_csv.py --help
# Expected: Shows conversion options


Test 2: Model Training

bash
python src/simple_classifier.py
# Expected: Trains model and shows accuracy


Test 3: Firewall Detection

bash
python src/final_firewall.py
# Expected: Starts firewall in detection mode


Test 4: Sample Data Analysis

bash
python -c "import pandas as pd; data=pd.read_csv('data/normal.csv'); print(data.head())"


---

🔧 Troubleshooting

Common Issues:

1. Missing Dependencies:
   bash
   pip install --upgrade pip
   pip install -r config/requirements.txt --force-reinstall
   
2. PCAP Conversion Error:
   · Ensure pyshark is installed
   · Check PCAP file permissions
   · Try: sudo apt install tshark (Linux)
3. Model Training Issues:
   · Check CSV file format
   · Ensure enough training data
   · Verify feature columns match expected format
4. Network Connectivity (Virtual Lab):
   · Verify IP addresses match configuration
   · Check firewall rules in pfSense
   · Ensure all VMs are on same network

---

📚 Additional Resources

Documentation:

· Project Report - Full project documentation
· Dataset Information - Data collection details
· Network Configuration - Lab setup details

References:

· pfSense Documentation: https://docs.netgate.com/
· Scikit-learn Tutorials: https://scikit-learn.org/stable/tutorial/
· Python Network Programming: https://docs.python.org/3/library/ipc.html

---

🆘 Support

For issues or questions:

1. Check the Project Report
2. Review error messages in terminal
3. Ensure all prerequisites are installed
4. Contact project team for assistance

---

📄 License

This project is for academic purposes as part of Taibah University coursework.
