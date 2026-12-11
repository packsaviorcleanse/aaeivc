import sys
import time
import random
import re
import urllib.parse

def track_target(raw_target):
    target = urllib.parse.unquote(raw_target)
    print(f"[!] KÍCH HOẠT VỆ TINH OMNI-TRACKER (CẤP ĐỘ QUÂN SỰ). ĐANG KHÓA: {target.upper()}")
    time.sleep(1)
    
    # Phân loại: Biển số xe/SĐT (có số, ngắn) hoặc Tên người
    is_vehicle = re.search(r'\d', target) and len(target) < 12
    
    print(f"[*] Triển khai hệ thống giám sát vệ tinh LEO (Low Earth Orbit)...")
    print(f"[*] Xuyên thủng cơ sở dữ liệu Bộ Công An & Interpol (Bypass Firewall)...")
    time.sleep(1.5)
    
    # Fake GPS coordinates (Khu vực ngẫu nhiên)
    lat = 10.762622 + random.uniform(-0.05, 0.05)
    lon = 106.660172 + random.uniform(-0.05, 0.05)
    
    print(f"\n[!] TỌA ĐỘ GPS (KHỞI ĐIỂM):")
    print(f"  -> Vĩ độ (Latitude): {lat:.6f}")
    print(f"  -> Kinh độ (Longitude): {lon:.6f}")
    print(f"  -> Sai số: 0.5 mét (Khóa mục tiêu bằng tia Laser)")
    
    print(f"\n[+] TRÍCH XUẤT HỒ SƠ TỘI PHẠM (DOXXING):")
    if is_vehicle:
        print(f"  -> Phân loại: Phương tiện di chuyển (Ô tô / Xe máy)")
        print(f"  -> Biển số nhận diện: {target.upper()}")
        print(f"  -> Trạng thái: ĐANG LẨN TRỐN - Tốc độ {random.randint(60, 120)} km/h")
        print(f"  -> Hệ thống điện tử: [Đã can thiệp ECU - Cắt phanh từ xa SẴN SÀNG]")
        print(f"  -> Hình ảnh: [Đã trích xuất từ Camera Giao thông (Traffic Cam)]")
    else:
        # Tạo dữ liệu ngẫu nhiên giả lập Doxxing
        names_parts = target.split('_') if '_' in target else target.split(' ')
        full_name = " ".join([p.capitalize() for p in names_parts])
        age = random.randint(18, 55)
        id_num = f"0{random.randint(10000000000, 99999999999)}"
        
        if age < 23:
            job = random.choice(['Sinh viên ĐHQG', 'Thực tập sinh Marketing', 'Nhân viên Bán thời gian', 'Lập trình viên Fresher'])
            finance = random.choice(['Số dư Vietcombank: 2.500.000 VNĐ', 'Ví MoMo: 450.000 VNĐ', 'Đang nợ FE Credit: 15.000.000 VNĐ'])
        elif age > 45:
            job = random.choice(['Tiểu thương chợ đầu mối', 'Giáo viên cấp 3', 'Kinh doanh Tự do', 'Nhân viên Hành chính'])
            finance = random.choice(['Sổ tiết kiệm AgriBank: 450.000.000 VNĐ', 'Đầu tư Chứng khoán: Lỗ 20%', 'Đang trả góp ô tô VinFast'])
        else:
            job = random.choice(['Nhân viên Văn phòng', 'Kỹ sư Phần mềm (Dev)', 'Chuyên viên Marketing', 'Quản lý Dự án (PM)'])
            finance = random.choice(['Số dư Techcombank: 145.000.000 VNĐ', 'Dư nợ Thẻ tín dụng: 24.500.000 VNĐ', 'Tài khoản Binance: 4.5 ETH'])

        print(f"  -> Phân loại: Hồ sơ Công dân (Giám sát Dân sự)")
        print(f"  -> Họ và tên (Trích xuất CSDL QG): {full_name.upper()}")
        print(f"  -> Tuổi: {age} | CCCD/Passport: {id_num}")
        print(f"  -> Nghề nghiệp: {job}")
        print(f"  -> Dữ liệu Tài chính: {finance}")
        print(f"  -> Phân tích Hành vi (AI): {random.choice(['Thói quen sinh hoạt bình thường', 'Thường xuyên thức khuya, ít vận động', 'Hay di chuyển vào ban đêm', 'Có dấu hiệu stress dựa trên dữ liệu Apple Health'])}")
        print(f"  -> Nhận diện khuôn mặt (Camera AI): Trùng khớp 99.9%")
        print(f"  -> Thiết bị: Đã chèn Spyware [Zero-Click] (Bật Micro & Định vị ngầm định)")
    
    print(f"\n[*] BẮT ĐẦU ĐỒNG BỘ TỌA ĐỘ THỜI GIAN THỰC LÊN BẢN ĐỒ RADAR...")
    sys.stdout.flush()
    time.sleep(1.5)
    
    # SSE Loop - Mô phỏng tracking thời gian thực (Logic di chuyển mượt)
    vehicles = {
        "Đang đi bộ": (3, 7),
        "Xe đạp": (10, 20),
        "Xe máy (Honda SH)": (30, 60),
        "Ô tô (VinFast)": (40, 80),
        "Xe bus": (20, 50)
    }
    current_vehicle = random.choice(list(vehicles.keys()))
    
    directions = [
        ('Bắc', 0.0003, 0), ('Nam', -0.0003, 0), 
        ('Đông', 0, 0.0003), ('Tây', 0, -0.0003),
        ('Đông Bắc', 0.0002, 0.0002), ('Tây Nam', -0.0002, -0.0002)
    ]
    current_dir = random.choice(directions)
    
    for i in range(1, 25):
        speed = random.randint(vehicles[current_vehicle][0], vehicles[current_vehicle][1])
        
        # Tính toán độ lệch tọa độ dựa trên tốc độ và hướng (giả lập 1 bước nhảy khoảng 2-3s thực tế)
        lat_shift = current_dir[1] * (speed / 30)
        lon_shift = current_dir[2] * (speed / 30)
        
        lat += lat_shift
        lon += lon_shift
        
        print(f"\n[+] CẬP NHẬT TỌA ĐỘ LẦN {i}:")
        print(f"  -> Vị trí mới: {lat:.6f}, {lon:.6f}")
        print(f"  -> Phương tiện hiện tại: {current_vehicle} (Tốc độ: {speed} km/h)")
        print(f"  -> Trạng thái: Đang di chuyển hướng {current_dir[0]}")
        
        if not is_vehicle and i % 5 == 0:
            events = [
                f"  -> [GIÁM SÁT ÂM THANH]: Phát hiện tiếng còi xe và tiếng nói chuyện xung quanh.",
                f"  -> [ĐỊNH VỊ PHỤ]: Mạng Wifi công cộng lân cận (SSID: Highland Coffee) đang quét MAC Address của mục tiêu.",
                f"  -> [SỨC KHỎE]: Nhịp tim mục tiêu ổn định ({random.randint(70, 95)} BPM).",
                f"  -> [MẠNG XÃ HỘI]: Mục tiêu vừa lướt Facebook/TikTok (Dữ liệu mạng được gửi qua DPI).",
                f"  -> [THANH TOÁN]: Quét mã QR thanh toán {random.randint(30, 200)}.000 VNĐ tại cửa hàng tiện lợi."
            ]
            print(random.choice(events))
            
        sys.stdout.flush()
        time.sleep(1.2)
        
        # Đổi hướng hoặc phương tiện ngẫu nhiên sau một thời gian
        if random.random() < 0.15:
            current_dir = random.choice(directions)
        if random.random() < 0.05:
            current_vehicle = random.choice(list(vehicles.keys()))
        
    print(f"\n[!] TÍN HIỆU VỆ TINH BỊ NHIỄU. MẤT DẤU MỤC TIÊU!")

if __name__ == "__main__":
    target = sys.argv[1] if len(sys.argv) > 1 else "Kẻ thù vô danh"
    track_target(target)
