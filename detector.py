import time
import os
import requests

log_file_path = "network_traffic.log"
# Ensure this matches your exact n8n Test URL string
N8N_WEBHOOK_URL = "https://assistant01tulsi.app.n8n.cloud/webhook-test/scada-cyber-alert"

# Threat dictionary verification map (HashMap logic)
threat_signatures = {
    "FORCE_SHUTDOWN_REACTOR": "UNAUTHORIZED CRITICAL INFRASTRUCTURE COMMAND OVERRIDE",
    "SQL_INJECT_BYPASS": "DATABASE AUTHENTICATION BYPASS ATTEMPT",
    "BUFFER_OVERFLOW_TEST": "MEMORY CORRUPTION / PLC EXPLOIT ATTEMPT",
    "NMAP_STEALTH_SCAN": "RECONNAISSANCE / NETWORK PORT SCANNING ACTIVITY"
}

print("=" * 50)
print("SCADA INFRASTRUCTURE INTRUSION DETECTOR ACTIVE")
print("Monitoring 'network_traffic.log' for threat footprints...")
print("=" * 50 + "\n")

# 1. Verification loop to wait for the log file creation
while not os.path.exists(log_file_path):
    print("Waiting for grid simulator to generate log sequence...")
    time.sleep(2)

# 2. Open file stream
file = open(log_file_path, "r")
file.seek(0, os.SEEK_END)

# 3. Main tracking loop
while True:
    line = file.readline()
    
    if not line:
        time.sleep(0.1)
        continue

    clean_line = line.strip()
    print(f"[MONITOR] Processing telemetry: {clean_line}")

    # Check for signature footprints inside the text line
    for signature, attack_type in threat_signatures.items():
        if signature in clean_line:
            print("\n" + "💥" * 25)
            print("🛑 INTRUSION DETECTION SYSTEM ALERT TRIGGERED!")
            print(f"⚠️ THREAT CLASSIFICATION: {attack_type}")
            print(f"📋 RAW ATTACK PAYLOAD  : {clean_line}")
            print("💥" * 25 + "\n")

            # 📦 PACKAGE THE ALERT DATA INTO JSON FORMAT
            payload_data = {
                "alert_type": attack_type,
                "threat_signature": signature,
                "raw_log_payload": clean_line,
                "incident_timestamp": str(time.time())
            }

            # 🚀 DISPATCH DATA PACK DIRECTLY TO N8N
            try:
                response = requests.post(N8N_WEBHOOK_URL, json=payload_data)
                print(f"[SOAR LINK] Data successfully dispatched to n8n platform. Status: {response.status_code}")
            except Exception as e:
                print(f"[ERROR] Could not connect to n8n automation gateway: {e}")
                
            break
