# free signals: https://194-242-56-10.sslip.io/m/gh
import sys
import datetime
import os

def generate_report(target):
    print(f"\n\033[92m[*] Đang biên soạn Báo cáo Tối mật cho mục tiêu: {target}...\033[0m")
    
    # Tạo thư mục chứa báo cáo nếu chưa có
    if not os.path.exists('reports'):
        os.makedirs('reports')
        
    date_str = datetime.datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    filename = f"reports/REDTEAM_REPORT_{target}_{date_str}.md"
    
    report_content = f"""# BÁO CÁO TRINH SÁT & ĐÁNH GIÁ MẬT MÃ (CRYPTOMAPPER)
**Mục tiêu:** `{target}`
**Thời gian quét:** `{datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")}`
**Mức độ:** `TUYỆT MẬT`
**Thực hiện bởi:** `Chỉ huy Tối cao (Hệ thống Tự động)`

---

## 1. TỔNG QUAN CHIẾN DỊCH
Chiến dịch đã sử dụng Hệ thống CryptoMapper (Dual-Core) để rà quét toàn diện Bề mặt Tấn công Mật mã của mục tiêu {target}. Các hướng tấn công bao gồm: Cổng Web (443), Cổng Quản trị (22), OSINT (Shodan) và Dò tìm Cloud (AWS S3).

## 2. KẾT QUẢ ĐÁNH GIÁ CỤC BỘ (LÕI 1)
*Hệ thống đã nã các loạt đạn Cipher cũ vào cổng 443 và bắt Banner cổng 22.*
- **Đánh giá sơ bộ:** Cần xem lại file Log để biết mục tiêu có chặn RC4, DES hay không.

## 3. KẾT QUẢ TRINH SÁT KÉP VÀ OSINT (LÕI 2 & LÕI 3)
- **Tình trạng Rò rỉ Đám mây (AWS S3):** Đã dò quét các tọa độ khả nghi.
- **Phân tích PKI & Chữ ký số:** Chứng chỉ của mục tiêu đã được trích xuất và đo lường độ dài khóa.

## 4. KHUYẾN NGHỊ BẺ KHÓA (LÕI 5)
- Nếu thu thập được Hash từ mục tiêu, khuyến nghị sử dụng Hashcat với tham số phần cứng chuyên dụng (GPU Pass-through) như đã sinh ra trong Log điều khiển.

---
*Báo cáo được sinh tự động bởi CryptoMapper Engine.*
"""

    with open(filename, "w", encoding="utf-8") as f:
        f.write(report_content)
        
    print(f"\033[93m[+] Đã xuất bản báo cáo thành công tại: {filename}\033[0m")

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Lệnh chuẩn: python3 report_gen.py <muc_tieu>")
        sys.exit(1)
        
    generate_report(sys.argv[1])
