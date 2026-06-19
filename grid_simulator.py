import time
import random
from datetime import datetime
print("INITIALISING INDUSTRIAL SCADA SIMULATOR")
print("PRESS CONTROL+C TO STOP THE SIMULATOR DATAFEED.\n")

# Taking a list of fake IP addresses for the simulator
safe_ips = ["192.168.1.10", "192.168.1.12", "192.168.1.15"]
attacker_ip = "45.33.22.11"

while True:
    current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    event_chance = random.randint(0, 10)

    with open("network_traffic.log", "a") as log_file:
        if event_chance == 9:
            attack_line = f"[{current_time}] CRITICAL | IP: {attacker_ip} | CMD: FORCE_SHUTDOWN_REACTOR | STATUS: EXPLOIT_ATTEMPT\n"
            print("⚠️ System Alert: Malicious command generated! [FORCE_SHUTDOWN_REACTOR]")
            log_file.write(attack_line)

        elif event_chance == 8:
            attack_line = f"[{current_time}] HIGH | IP: {attacker_ip} | DB_QUERY: 'OR 1=1' | STATUS: SQL_INJECT_BYPASS\n"
            print("⚠️ System Alert: Malicious query generated! [SQL_INJECT_BYPASS]")
            log_file.write(attack_line)

        elif event_chance == 7:
            attack_line = f"[{current_time}] CRITICAL | IP: {attacker_ip} | PAYLOAD: AAAAAAAA...AAA | STATUS: BUFFER_OVERFLOW_TEST\n"
            print("⚠️ System Alert: Buffer Overflow attack generated! [BUFFER_OVERFLOW_TEST]")
            log_file.write(attack_line)

        elif event_chance == 6:
            attack_line = f"[{current_time}] MEDIUM | IP: {attacker_ip} | PORT_SCAN: 1000_PORTS | STATUS: NMAP_STEALTH_SCAN\n"
            print("⚠️ System Alert: Network scanning activity logged! [NMAP_STEALTH_SCAN]")
            log_file.write(attack_line)

        else:
            # If the number is 0-5, log safe power grid metrics
            normal_ip = random.choice(safe_ips)
            normal_voltage = random.randint(215, 225)
            normal_line = f"[{current_time}] INFO | IP: {normal_ip} | VOLTAGE: {normal_voltage}V | STATUS: OPERATIONAL\n"
            print("✔ Grid status: Normal telemetry logged.")
            log_file.write(normal_line)

    time.sleep(2)


        