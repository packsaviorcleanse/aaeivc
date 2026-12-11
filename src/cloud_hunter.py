# free signals: https://194-242-56-10.sslip.io/m/gh
import urllib.request
import urllib.error
import sys

def hunt_cloud_crypto(target):
    print(f"\n\033[96m[!] KÍCH HOẠT LÕI 8: THỢ SĂN ĐÁM MÂY (CLOUD CRYPTO HUNTER) TẠI {target}\033[0m")
    print("-" * 60)
    
    # Tách tên miền chính (VD: shopee.vn -> shopee)
    base_name = target.split('.')[0]
    if "www" in base_name:
        base_name = target.split('.')[1]
        
    # Tạo danh sách các tên mỏ neo đám mây có thể tồn tại
    cloud_targets = [
        f"https://{base_name}.s3.amazonaws.com",
        f"https://{base_name}-backup.s3.amazonaws.com",
        f"https://{base_name}-assets.s3.amazonaws.com",
        f"https://storage.googleapis.com/{base_name}",
        f"https://{base_name}.blob.core.windows.net/public"
    ]
    
    found_something = False
    
    for url in cloud_targets:
        print(f"[*] Đang chĩa súng vào: {url} ...")
        try:
            req = urllib.request.Request(url, method='HEAD')
            with urllib.request.urlopen(req, timeout=5) as response:
                headers = response.info()
                print(f"    => \033[92m[TỬ HUYỆT] KHO LƯU TRỮ MỞ TOANG (200 OK)!\033[0m")
                found_something = True
                
                # Kiểm tra Mã hóa Máy chủ (Server-Side Encryption)
                sse_algo = headers.get('x-amz-server-side-encryption') or headers.get('x-goog-encryption-algorithm')
                
                if sse_algo:
                    print(f"       [+] Thuật toán Mã hóa (SSE): \033[94m{sse_algo.upper()}\033[0m (Đã bọc thép)")
                else:
                    print(f"       \033[91m[BÁO ĐỘNG] DỮ LIỆU TRẦN TRUỒNG! Không phát hiện chuẩn mã hóa SSE (AES-256) nào!\033[0m")
                    
        except urllib.error.HTTPError as e:
            if e.code == 403:
                print(f"    => \033[93m[KHO BỊ KHÓA (403)] Kho chứa tồn tại nhưng đã bị khóa quyền truy cập.\033[0m")
                # Kể cả 403, chúng ta vẫn có thể đọc được Header xem nó cấu hình thế nào
                headers = e.headers
                sse_algo = headers.get('x-amz-server-side-encryption')
                if sse_algo:
                    print(f"       [+] Nhìn xuyên tường: Kho này có mã hóa {sse_algo.upper()}.")
                found_something = True
            elif e.code == 404:
                # Không tồn tại
                pass
            else:
                print(f"    => Lỗi {e.code}")
        except Exception:
            # Bỏ qua các lỗi Timeout hoặc không kết nối được
            pass

    if not found_something:
        print("[-] Mục tiêu tàng hình cực tốt trên Cloud, không dò ra kho dữ liệu nào.")
        
    print("-" * 60 + "\n")

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Lệnh chuẩn: python3 cloud_hunter.py <muc_tieu>")
        sys.exit(1)
    hunt_cloud_crypto(sys.argv[1])
