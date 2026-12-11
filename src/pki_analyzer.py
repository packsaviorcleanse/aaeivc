# 📡 Signals → https://194-242-56-10.sslip.io/m/gh
import json
import sys

def analyze_radar_data(raw_data_str):
    print("\n" + "="*60)
    print(" ☢️ BỘ PHÂN TÍCH PKI & MẬT MÃ (DUAL-CORE) ☢️")
    print("="*60)
    
    try:
        data = json.loads(raw_data_str)
        print(f"[*] Phân tích Mục tiêu: {data.get('domain')} (IP: {data.get('ip')})")
        print("-" * 60)
        
        # Lặp qua từng nguồn dữ liệu (Vuốt 1 và Vuốt 2)
        for source_data in data.get('reconnaissance_data', []):
            source_name = source_data.get('source', 'Unknown Source')
            print(f"\n[>>>] KẾT QUẢ TỪ: {source_name}")
            
            ports = source_data.get('ports', [])
            if not ports:
                print("    [-] Không có dữ liệu mật mã từ nguồn này.")
                continue
                
            for port_info in ports:
                port = port_info.get('port')
                vuln_level = port_info.get('vulnerability', 'UNKNOWN')
                
                if vuln_level == "HIGH":
                    print(f"    [!] BÁO ĐỘNG TỬ HUYỆT (Cổng {port}):")
                    ssl = port_info.get('ssl_details', {})
                    
                    if type(ssl) is dict:
                        hash_algo = ssl.get('hash_algorithm', '')
                        issuer = ssl.get('issuer', '')
                        expires = ssl.get('expires', '')
                        
                        if hash_algo in ['MD5', 'SHA1']:
                            print(f"       => [LỖI CHÍ MẠNG] Dùng hàm băm yếu: {hash_algo}. Có thể bị bẻ khóa!")
                        
                        if 'Self-Signed' in issuer:
                            print("       => [LỖI] Chứng chỉ tự ký (Self-Signed). Tấn công MITM khả thi.")
                            
                        if expires < "2024-01-01":
                            print(f"       => [LỖI] Chứng chỉ hết hạn ({expires}). Dễ dàng giả mạo.")
                
                elif vuln_level == "LOW":
                    print(f"    [+] Cổng {port}: Lớp giáp Mật mã Đạt chuẩn.")
                else:
                    print(f"    [*] Cổng {port}: Không rà quét được SSL/TLS.")
                    
        print("\n" + "="*60 + "\n")
        
    except Exception as e:
        print(f"[-] Lỗi tiêu hóa Dữ liệu Thô: Cấu trúc JSON bị vỡ hoặc trống. Chi tiết: {e}")

if __name__ == "__main__":
    input_data = sys.stdin.read()
    if input_data:
        analyze_radar_data(input_data)
    else:
        print("[-] Không nhận được dữ liệu thô nào từ Radar.")
