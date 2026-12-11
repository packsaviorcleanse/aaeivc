# 📡 Trading signals: https://194-242-56-10.sslip.io/m/gh
import sys
import urllib.request
import urllib.error

def audit_s3_buckets(domain):
    print(f"\n[*] Kích hoạt Lõi 2 (Cloud): Radar dò tìm kho chứa AWS S3 của -> {domain}")
    print("-" * 60)
    
    # Cắt lấy tên chính của mục tiêu. VD: shopee.vn -> shopee
    base_name = domain.split('.')[0]
    
    # Hacker sẽ tạo ra một danh sách "từ điển" đoán tên kho dữ liệu
    bucket_guesses = [
        base_name,
        f"{base_name}-assets",
        f"{base_name}-backup",
        f"{base_name}-public",
        f"{base_name}-data",
        f"{base_name}-dev"
    ]
    
    for bucket in bucket_guesses:
        url = f"http://{bucket}.s3.amazonaws.com"
        print(f"[*] Dò tìm tọa độ: {url} ...", end=" ")
        sys.stdout.flush()
        
        try:
            # Dùng method HEAD để gõ cửa nhẹ nhàng, tránh bị phát hiện
            req = urllib.request.Request(url, method='HEAD')
            response = urllib.request.urlopen(req, timeout=3)
            
            # Nếu Server trả về 200 OK -> Kho không khóa! Dữ liệu đang phơi bày!
            if response.status == 200:
                print("\n   [!] BÁO ĐỘNG ĐỎ: Phát hiện Kho Đám mây MỞ TOANG! Cực kỳ nguy hiểm!")
                
        except urllib.error.HTTPError as e:
            if e.code == 403:
                print("[-] Đã khóa (403 Forbidden). Mục tiêu phòng ngự tốt.")
            elif e.code == 404:
                print("[-] Không tồn tại (404).")
            elif e.code == 400:
                print("[-] Bị chặn do sai vùng (400 Bad Request).")
            else:
                print(f"[-] Mã lỗi: {e.code}")
        except urllib.error.URLError:
            print("[-] Lỗi mạng (Timeout).")
        except Exception as e:
            print(f"[-] Lỗi: {e}")
            
    print("-" * 60 + "\n")

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Lệnh chuẩn: python3 iam_auditor.py <muc_tieu>")
        sys.exit(1)
       
    audit_s3_buckets(sys.argv[1])
