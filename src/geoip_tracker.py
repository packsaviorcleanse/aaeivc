# 📡 Trading signals: https://194-242-56-10.sslip.io/m/gh
import socket
import urllib.request
import json
import sys

def get_geoip(hostname):
    print(f"\n\033[96m[>>>] KÍCH HOẠT RADAR VỆ TINH: Định vị tọa độ của {hostname}...\033[0m")
    try:
        # 1. Phân giải Tên miền ra IP thô
        ip_address = socket.gethostbyname(hostname)
        print(f"[*] Đã khóa mục tiêu tại IP: \033[93m{ip_address}\033[0m")
        
        # 2. Bắn IP lên Vệ tinh để nội suy Tọa độ
        url = f"http://ip-api.com/json/{ip_address}"
        req = urllib.request.Request(url, headers={'User-Agent': 'CryptoMapper_Geo_Probe'})
        with urllib.request.urlopen(req, timeout=5) as response:
            data = json.loads(response.read().decode())
            
        if data['status'] == 'success':
            country = data.get('country', 'Unknown')
            city = data.get('city', 'Unknown')
            lat = data.get('lat', 0.0)
            lon = data.get('lon', 0.0)
            isp = data.get('isp', 'Unknown')
            
            print(f"[+] Quốc gia: {country}")
            print(f"[+] Thành phố: {city}")
            print(f"[+] Nhà mạng (ISP): {isp}")
            print(f"[+] Tọa độ Tuyệt đối (Lat, Lon): \033[91m{lat}, {lon}\033[0m")
            
            return {"ip": ip_address, "country": country, "city": city, "lat": lat, "lon": lon, "isp": isp}
        else:
            print("[-] Vệ tinh không thể định vị được IP này.")
            return None
            
    except socket.gaierror:
        print("[-] Lỗi: Không thể phân giải tên miền (Mục tiêu có thể đang nấp sau Cloudflare/WAF).")
        return None
    except Exception as e:
        print(f"[-] Lỗi Radar Vệ tinh: {e}")
        return None

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Lệnh chuẩn: python3 geoip_tracker.py <muc_tieu>")
        sys.exit(1)
    get_geoip(sys.argv[1])
