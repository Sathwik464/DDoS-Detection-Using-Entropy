import streamlit as st
import random
import math
from collections import Counter

# -------------------------------
# Packet Generation
# -------------------------------
def generate_packets(packet_count, attack=False):
    packets = []
    
    if attack:
        for _ in range(packet_count):
            ip = f"192.168.{random.randint(0,255)}.{random.randint(0,255)}"
            packets.append(ip)
    else:
        normal_ips = ["192.168.1.1", "192.168.1.2", "192.168.1.3"]
        for _ in range(packet_count):
            packets.append(random.choice(normal_ips))
    
    return packets

# -------------------------------
# Entropy Calculation
# -------------------------------
def calculate_entropy(packets):
    count = Counter(packets)
    total = len(packets)
    entropy = 0
    
    for freq in count.values():
        p = freq / total
        entropy -= p * math.log2(p)
    
    return entropy

# -------------------------------
# DDoS Detection
# -------------------------------
def detect_ddos(entropy, threshold=3.0):
    return "DDoS Attack Detected" if entropy > threshold else "Normal Traffic"

# -------------------------------
# Streamlit UI
# -------------------------------
st.set_page_config(page_title="DDoS Detection using Entropy", layout="centered")

st.title("🚨 DDoS Attack Detection using Entropy")
st.write("This application detects DDoS attacks by analyzing the randomness of incoming packets using entropy.")

traffic_type = st.radio(
    "Select Traffic Type:",
    ("Normal Traffic", "DDoS Traffic")
)

packet_count = st.slider("Number of Packets", 50, 500, 100)

if st.button("Analyze Traffic"):
    attack = True if traffic_type == "DDoS Traffic" else False
    
    packets = generate_packets(packet_count, attack)
    entropy = calculate_entropy(packets)
    result = detect_ddos(entropy)
    
    st.subheader("🔍 Analysis Result")
    st.write(f"**Calculated Entropy:** {entropy:.4f}")
    st.write(f"**Traffic Status:** {result}")

    if attack and "DDoS" in result:
        st.success("Correctly detected DDoS traffic.")
    elif not attack and "Normal" in result:
        st.success("Correctly detected normal traffic.")
    else:
        st.error("Incorrect detection.")

# -------------------------------
# Accuracy Test Section
# -------------------------------
st.markdown("---")
st.subheader("📊 Detection Accuracy Test")

if st.button("Run Accuracy Test"):
    results = []
    
    for _ in range(10):
        packets = generate_packets(100, attack=False)
        entropy = calculate_entropy(packets)
        results.append(("Normal", detect_ddos(entropy)))
    
    for _ in range(10):
        packets = generate_packets(100, attack=True)
        entropy = calculate_entropy(packets)
        results.append(("DDoS", detect_ddos(entropy)))
    
    correct = sum(
        1 for actual, predicted in results
        if (actual == "Normal" and "Normal" in predicted) or
           (actual == "DDoS" and "DDoS" in predicted)
    )
    
    accuracy = (correct / len(results)) * 100
    
    st.write(f"**Detection Accuracy:** {accuracy:.2f}%")
