# 📡 Signals → https://194-242-56-10.sslip.io/m/gh
import urllib.request
import json
import sys

def hackertarget_fallback(target):
    print(f"\n\033[93m[*] Chuyển hướng sang Vệ tinh Dự phòng (HackerTarget)...\033[0m")
    url = f"https://api.hackertarget.com/hostsearch/?q={target}"
    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req, timeout=10) as response:
            data = response.read().decode('utf-8')
            
        if "error" in data.lower() or "no records" in data.lower():
            print("[-] Vệ tinh dự phòng không tìm thấy dữ liệu.")
            return
            
        lines = data.strip().split('\n')
        subdomains = [line.split(',')[0] for line in lines if ',' in line]
        
        print(f"\n\033[96m[>>>] CÁC BÓNG MA (SUBDOMAINS) TỪ VỆ TINH DỰ PHÒNG:\033[0m")
        for sub in sorted(set(subdomains)):
            print(f"    - \033[97m{sub}\033[0m")
            
        print(f"\n[*] Đã trục vớt thành công \033[91m{len(set(subdomains))}\033[0m Tên miền phụ.")
        print("[!] HÃY DÙNG CHÚNG LÀM MỤC TIÊU CHO LÕI 1 VÀ 2!")
        
    except Exception as e:
        print(f"[-] Vệ tinh dự phòng cũng bị sập: {e}")

def extract_subdomains_from_past(target):
    print(f"\n\033[95m[!] KÍCH HOẠT LÕI 7: CỖ MÁY THỜI GIAN (OSINT LỊCH SỬ) TẠI {target}\033[0m")
    print("-" * 60)
    print("\033[93m[*] Đang lục lọi Kho Lưu Trữ Chứng Chỉ Toàn Cầu (crt.sh)...\033[0m")
    
    url = f"https://crt.sh/?q=%.{target}&output=json"
    
    try:
        req = urllib.request.Request(
            url, 
            headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) CryptoMapper'}
        )
        
        with urllib.request.urlopen(req, timeout=15) as response:
            data = response.read().decode('utf-8')
            
            try:
                cert_logs = json.loads(data)
            except json.JSONDecodeError:
                print("[-] crt.sh trả về dữ liệu rác.")
                hackertarget_fallback(target) # Kích hoạt dự phòng
                return
            
            if not cert_logs:
                print("[-] Không tìm thấy dấu vết lịch sử nào.")
                hackertarget_fallback(target)
                return

            unique_subdomains = set()
            for log in cert_logs:
                name_value = log.get('name_value', '')
                if '\n' in name_value:
                    for sub in name_value.split('\n'):
                        unique_subdomains.add(sub.strip().lower())
                else:
                    unique_subdomains.add(name_value.strip().lower())

            clean_subdomains = [sub for sub in unique_subdomains if not sub.startswith('*')]
            
            print(f"\n\033[96m[>>>] CÁC BÓNG MA (SUBDOMAINS) TRONG QUÁ KHỨ VÀ HIỆN TẠI:\033[0m")
            for sub in sorted(clean_subdomains):
                print(f"    - \033[97m{sub}\033[0m")
                
            print(f"\n[*] Đã đào mộ thành công \033[91m{len(clean_subdomains)}\033[0m Tên miền phụ.")

    except urllib.error.HTTPError as e:
        print(f"[-] \033[91m[LỖI {e.code}] Vệ tinh crt.sh đang bị quá tải (DDoS/Quá nhiều truy vấn).\033[0m")
        hackertarget_fallback(target) # Kích hoạt dự phòng
    except Exception as e:
        print(f"[-] Kết nối đến crt.sh bị nghẽn: {e}")
        hackertarget_fallback(target)

    print("-" * 60 + "\n")

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Lệnh chuẩn: python3 time_travel.py <muc_tieu>")
        sys.exit(1)
        
    extract_subdomains_from_past(sys.argv[1])
