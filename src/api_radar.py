import shodan
import sys
import json
import socket
import ssl
from cryptography import x509
from cryptography.hazmat.backends import default_backend

# Ngài nhớ dán API Key của Shodan vào đây nhé (Nếu chưa có thì nó vẫn chạy Vuốt 2)
SHODAN_API_KEY = "Dbsz2MNwXo61FGhCReiYQ59nn6iEsb7x"

def passive_shodan_scan(ip_address, target):
    print(f"[*] VUỐT 1 (Thụ động - OSINT): Gọi Vệ tinh Shodan...", file=sys.stderr)
    radar_data = {"source": "Shodan OSINT (Passive)", "ports": []}
    
    if SHODAN_API_KEY == "YOUR_SHODAN_API_KEY_HERE" or SHODAN_API_KEY == "":
        print("[-] Cảnh báo: Thiếu Shodan API Key! Bỏ qua Vuốt 1.", file=sys.stderr)
        return radar_data
        
    try:
        api = shodan.Shodan(SHODAN_API_KEY)
        host_info = api.host(ip_address)
        
        for item in host_info['data']:
            port = item['port']
            vuln_level = "LOW"
            ssl_details = {}
            
            if 'ssl' in item:
                ssl_info = item['ssl']
                cipher = ssl_info.get('cipher', {}).get('name', 'Unknown')
                cert_info = ssl_info.get('cert', {})
                hash_algo = cert_info.get('sig_alg', 'UNKNOWN').upper()
                issuer = cert_info.get('issuer', {}).get('CN', 'Unknown')
                expires = cert_info.get('expires', '2099-01-01')
                
                if 'MD5' in hash_algo or 'SHA1' in hash_algo or "2024" > str(expires):
                    vuln_level = "HIGH"
                    
                ssl_details = {"cipher": cipher, "hash_algorithm": hash_algo, "issuer": issuer, "expires": str(expires)}
            
            radar_data["ports"].append({"port": port, "service": item.get('module', 'unknown'), "vulnerability": vuln_level, "ssl_details": ssl_details if ssl_details else "Không có SSL"})
            
        print(f"[+] Lấy thành công dữ liệu OSINT từ Shodan.", file=sys.stderr)
    except Exception as e:
        print(f"[-] Vuốt 1 trượt mục tiêu: {e}", file=sys.stderr)
        
    return radar_data

def active_direct_scan(target):
    print(f"[*] VUỐT 2 (Chủ động - Active): Xuyên thủng mục tiêu đoạt chứng chỉ thực...", file=sys.stderr)
    radar_data = {"source": "Direct Attack (Active)", "ports": []}
    port = 443
    
    context = ssl.create_default_context()
    context.check_hostname = False
    context.verify_mode = ssl.CERT_NONE
    
    try:
        with socket.create_connection((target, port), timeout=5) as sock:
            with context.wrap_socket(sock, server_hostname=target) as ssock:
                der_cert = ssock.getpeercert(binary_form=True)
                cipher_info = ssock.cipher()
                cert = x509.load_der_x509_certificate(der_cert, default_backend())
                
                issuer = cert.issuer.rfc4514_string()
                expires = cert.not_valid_after_utc.strftime("%Y-%m-%d")
                hash_algo = cert.signature_hash_algorithm.name.upper() if cert.signature_hash_algorithm else "UNKNOWN"
                
                vuln_level = "HIGH" if hash_algo in ['MD5', 'SHA1'] or "2024" > expires else "LOW"
                
                radar_data["ports"].append({
                    "port": port, "service": "https", "vulnerability": vuln_level,
                    "ssl_details": {"cipher": cipher_info[0], "hash_algorithm": hash_algo, "issuer": issuer, "expires": expires}
                })
        print(f"[+] Đoạt thành công Chứng chỉ Mật mã sống tại thời gian thực.", file=sys.stderr)
    except Exception as e:
        print(f"[-] Vuốt 2 bị bật ngược: {e}", file=sys.stderr)
        
    return radar_data

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Lệnh chuẩn: python3 api_radar.py <muc_tieu>", file=sys.stderr)
        sys.exit(1)
        
    target = sys.argv[1]
    try:
        ip_address = socket.gethostbyname(target)
    except:
        ip_address = "Unknown"
        
    print(f"=========================================", file=sys.stderr)
    print(f" 🚀 HỆ THỐNG TRINH SÁT KÉP (DUAL-CORE) 🚀", file=sys.stderr)
    print(f" Mục tiêu: {target} (IP: {ip_address})", file=sys.stderr)
    print(f"=========================================\n", file=sys.stderr)
    
    # Vận hành cả 2 Lõi cùng lúc
    passive_results = passive_shodan_scan(ip_address, target)
    active_results = active_direct_scan(target)
    
    # Gộp 2 cục dữ liệu thành 1 Siêu Báo Cáo JSON
    final_report = {
        "domain": target,
        "ip": ip_address,
        "reconnaissance_data": [passive_results, active_results]
    }
    
    print("\n[+] Bơm Dữ liệu Kép vào Ống xả (Pipe)...\n", file=sys.stderr)
    
    # Phun JSON ra ngoài
    print(json.dumps(final_report, indent=4))
