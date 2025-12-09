# Experiment Procedure

## Phase 1: Lab Setup
1. Created internal network in VirtualBox
2. Configured pfSense as default gateway
3. Set static IPs for all VMs
4. Tested connectivity with ping

## Phase 2: Traffic Collection
1. Captured normal traffic (browsing, SSH, DNS)
2. Simulated port scanning attacks
3. Used tcpdump for packet capture
4. Saved as PCAP files

## Phase 3: Data Processing
1. Converted PCAP to CSV using custom script
2. Extracted features (IPs, ports, protocols, timing)
3. Labeled data as NORMAL/SUSPICIOUS
4. Created training dataset

## Phase 4: ML Implementation
1. Trained classifier on extracted features
2. Evaluated model accuracy
3. Implemented real-time detection
4. Tested with various attack scenarios
