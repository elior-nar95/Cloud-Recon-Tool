# Cloud Recon & Network Auditor

## ☁️ Overview
A Python-based automation tool that leverages **Nmap** to perform security audits on cloud infrastructures. This tool identifies open ports, service versions, and potential misconfigurations in cloud environments.

## 🛠️ Features
* **Automated Port Scanning:** Scans for the most common 1,000 ports.
* **Service Version Detection:** Identifies the software and versions running on open ports.
* **Security Alerts:** Automatically flags dangerous open ports (e.g., SSH, Databases) that should be restricted in cloud environments.

## 🚦 How to Use
1. Ensure Nmap is installed: `sudo apt install nmap`.
2. Run the scanner:
   ```bash
   python3 cloud_scanner.py