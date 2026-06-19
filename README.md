# Autonomous SCADA Infrastructure Intrusion Prevention & Triage Suite

## 🌍 Operational Mission Context
This architecture was specifically developed to align with the core objectives of the IIT Kanpur Wadhwani School of AI: securing critical national infrastructure against high-risk cyberspace incursions. The system establishes an out-of-band monitoring matrix to protect legacy industrial endpoints (like power grid controllers, water utility valves, or PLC frameworks) that cannot natively support traditional resource-heavy host antivirus solutions.

## ⚙️ Core Technical Engineering
The suite leverages an asynchronous multi-process design operating over a shared, high-velocity data stream:
1. **Simulation Node (`pro.py`):** A multi-threaded baseline logic model simulating real-time SCADA sensor telemetry, alternating between safe operational voltage strings and random adversarial injection footprints.
2. **Detection Node (`detector.py`):** An independent network-log parsing watcher operating on non-blocking file-pointer loops. It utilizes an extensible signature hash matrix to flag multi-vector exploits in real-time.

## 🚨 Threat Vector Profiles Intercepted
- `FORCE_SHUTDOWN_REACTOR` ➔ Unauthorized Critical Infrastructure Overrule Command
- `SQL_INJECT_BYPASS` ➔ Database Authentication Manipulation Attempt
- `BUFFER_OVERFLOW_TEST` ➔ Memory Corruption Exploitation Sequence
- `NMAP_STEALTH_SCAN` ➔ Rogue Network Reconnaissance Mapping

## 🕸️ SOAR Remediation Architecture (n8n Integration)
To eliminate the devastating latency of human discovery, the detection node packages raw incident footprints into structured JSON arrays and dispatches web triggers over local API networks directly to a native **n8n orchestration framework**. 

The automation pipeline bypasses slow standard regex libraries by executing a low-overhead JavaScript string isolation script to pull out the attacker's IP footprint, automatically construct a Linux terminal firewall drop command (`sudo iptables -A INPUT -s [IP] -j DROP`), and route immediate text alert dispatches to incident response desks in under 5 milliseconds.
