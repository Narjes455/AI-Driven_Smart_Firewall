
import pandas as pd
from scapy.all import *
import os

def pcap_to_csv(pcap_file,csv_file, label):
    print(f"processing {pcap_file}...")

    packets = rdpcap(pcap_file)
    data = []

    for i, packet in enumerate(packets):

         try:
             if IP in packet: 
                 features = { 
                     'src_ip': packet[IP].src,         
                     'dst_ip': packet[IP].dst,
                     'protocol': packet[IP].proto,
                     'length': len(packet),
                     'ttl': packet[IP].ttl,
                     'sport': packet[TCP].sport if TCP in packet else 0,
                     'dport': packet[TCP].dport if TCP in packet else 0,
                     'flags': packet[TCP].flags if TCP in packet else 0,
                     'label': label
                 }
                 data.append(features)

         except:   
             continue 

    df = pd.DataFrame(data)
    df.to_csv(csv_file, index=False)
    print(f"Saved {len(data)} pakets to {csv_file}")
    return df

print(f"Starting PCAP to CSV conversion...")

normal_df = pcap_to_csv('normal_traffic.pcap', 'normal.csv', 0)
suspicious_df = pcap_to_csv('suspicious_traffic.pcap', 'suspicious.csv', 1)

print(f"Conversion comleted!")
print(f" Normal packets: {len(normal_df)}")
print(f" Suspicious packets: {len(suspicious_df)}")

