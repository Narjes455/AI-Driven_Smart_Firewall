# Dataset Information - AI Smart Firewall Project

## Overview
Real network traffic data collected during project experiments for training and testing the AI firewall.

## Files Description

### 1. normal.csv (154 KB)
- *Description:* Normal network traffic features extracted from PCAP
- *Size:* 154,467 bytes
- *Content:* Features like timestamp, source/destination IPs, ports, protocols, etc.
- *Records:* Normal browsing and communication traffic

### 2. normal_traffic.pcap (3.1 MB)
- *Description:* Raw packet capture of normal network traffic
- *Size:* 3,143,511 bytes
- *Capture Tool:* tcpdump
- *Traffic Type:* Legitimate HTTP, DNS, TCP connections
- *Duration:* [Add duration if known]

### 3. suspicious.csv (833 bytes)
- *Description:* Suspicious traffic features (port scanning attack)
- *Size:* 833 bytes
- *Content:* Features of port scanning activity
- *Attack Type:* TCP port scanning

### 4. suspicious_traffic.pcap (2.5 KB)
- *Description:* Raw packet capture of port scanning attack
- *Size:* 2,551 bytes
- *Attack Tool:* nmap or similar
- *Scan Type:* TCP SYN scan
- *Target:* Ubuntu Server (192.168.1.100)

## Data Collection Environment
- *Virtual Lab:* Oracle VM VirtualBox
- *Network:* 192.168.1.0/24
- *Attacker:* Kali Linux (192.168.1.103)
- *Target:* Ubuntu Server 22.04 (192.168.1.100)
- *Firewall:* pfSense (192.168.1.1)

## Usage
- Use CSV files for machine learning training
- Use PCAP files for packet-level analysis
- Normal vs Suspicious comparison for anomaly detection

## Notes
- Data collected on [Date]
- Used for training AI firewall classification model
- Real experimental data from project testing
