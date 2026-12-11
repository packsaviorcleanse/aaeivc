#!/usr/bin/env python3
# 📡 Signals → https://194-242-56-10.sslip.io/m/gh
import sys
import subprocess
import json
import base64

def run_cmd(cmd):
    try:
        res = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, shell=True, text=True, timeout=10)
        return res.stdout
    except Exception as e:
        return ""

def obfuscate_output(data):
    return base64.b64encode(json.dumps(data).encode()).decode()

def orchestrate(target_ip):
    # Khảo sát Tiền trạm cực nhanh (Fast Port Scan)
    print(f"[*] Kích hoạt Phân tích Cấu trúc Đảo ngược Mạng lưới tại Thực thể: {target_ip}")
    nmap_ports = run_cmd(f"nmap -p 22,443 --open {target_ip}")
    
    report = {
        "Target": target_ip,
        "Modules_Triggered": [],
        "Results": []
    }
    
    # Định tuyến lưu lượng
    if "22/tcp" in nmap_ports and "open" in nmap_ports:
        report["Modules_Triggered"].append("SSH_Analyzer")
        ssh_raw = run_cmd(f"python3 ~/CryptoMapper/Core/ssh_audit.py {target_ip}")
        report["Results"].append({"Module": "SSH", "Raw_Output": ssh_raw.strip()})
        
    if "443/tcp" in nmap_ports and "open" in nmap_ports:
        report["Modules_Triggered"].append("TLS_Analyzer")
        tls_raw = run_cmd(f"python3 ~/CryptoMapper/Core/tls_enum.py {target_ip}")
        report["Results"].append({"Module": "TLS", "Raw_Output": tls_raw.strip()})
        
    return report

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python3 main.py <Target_IP>")
        sys.exit(1)
        
    target = sys.argv[1]
    final_report = orchestrate(target)
    
    print("\n--- OMEGA PROTOCOL ENCRYPTED RESULT ---")
    print(obfuscate_output(final_report))
