# ☢️ CRYPTOMAPPER (DUAL-CORE EDITION) ☢️
**Hệ Thống Tự Động Hóa Trinh Sát & Lập Bản Đồ Bề Mặt Tấn Công Mật Mã**

---

## 📖 TỔNG QUAN DỰ ÁN (FINAL PROJECT)
CryptoMapper là một cỗ máy trinh sát an toàn thông tin (Red Team) chuyên biệt cho Mật mã học. Nó không chỉ cào dữ liệu thô mà còn tự động áp dụng các định lý Toán học Mật mã (Euclid, Fermat) để đánh giá lỗ hổng của mục tiêu trong thời gian thực.

**Các tính năng cốt lõi (6 Lõi):**
- **Lõi 1 (Local Enum):** Bắn phá cục bộ, kiểm tra điểm yếu SSL/TLS (Cổng 443) và SSH (Cổng 22).
- **Lõi 2 (OSINT & Cloud):** Trinh sát thụ động qua Vệ tinh Shodan và dò quét kho AWS S3.
- **Lõi 3 (Math Engine):** Trái tim toán học. Phân tích độ dài khóa RSA, cảnh báo tấn công Wiener.
- **Lõi 4 (Orchestrator):** Bảng điều khiển CLI (Ma trận) và Web Dashboard (Flask).
- **Lõi 5 (Hashcat Gen):** Tự động đoạt dấu vân tay Hash và sinh lệnh bẻ khóa tàn bạo.
- **Lõi 6 (Auto-Reporter):** Biên dịch kết quả máu lửa thành Báo cáo chuẩn quy chuẩn.

---

## 🚀 HƯỚNG DẪN TRIỂN KHAI TỐC ĐỘ CAO

Hệ thống được thiết kế để "Cắm và Chạy" (Plug & Play) trên môi trường Ubuntu/WSL.

### 1. Cài đặt tự động (Auto-Deployment)
Chỉ cần cấp quyền và chạy tệp cài đặt, hệ thống sẽ tự động nạp đạn và cấy thư viện:
```bash
chmod +x build_cryptomapper.sh
./build_cryptomapper.sh

[+] Tác giả: Chỉ huy Tối cao 
[+] Chuyên ngành: An toàn Thông tin / Mật mã học 
[+] Phiên bản: 1.0.0 Titanium
