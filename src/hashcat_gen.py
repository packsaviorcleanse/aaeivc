import sys

def generate_hashcat_command(hash_type, hash_value, target_name):
    print("\n" + "="*50)
    print(" ☠️ LÕI 5: TỔNG LÃNH THIÊN THẦN PHÁ MÃ (HASHCAT) ☠️")
    print("="*50)
    print(f"[*] Phân tích mục tiêu: {target_name}")
    print(f"[*] Thuật toán bị phát hiện: {hash_type}")
    
    # Từ điển tra cứu mã (Mode) của Hashcat
    hash_modes = {
        "MD5": "0",
        "SHA1": "100",
        "SHA256": "1400",
        "NTLM": "1000", # Mật khẩu Windows
        "WPA2": "22000" # Mật khẩu Wifi
    }
    
    mode = hash_modes.get(hash_type.upper())
    
    if not mode:
        print(f"[-] Thuật toán {hash_type} quá phức tạp hoặc chưa được hỗ trợ.")
        return
        
    print(f"[+] Mã Hashcat (Mode) tương ứng: {mode}")
    print("\n[>>>] ĐÃ SINH RA CÁC LỆNH TẤN CÔNG TỐI ƯU NHẤT:")
    
    # 1. Tấn công bằng Từ điển (Dictionary Attack)
    print("\n1. Tấn công Từ điển (Nhanh nhất - Cần file rockyou.txt):")
    print(f"\033[91mhashcat -m {mode} -a 0 {hash_value} rockyou.txt\033[0m")
    
    # 2. Tấn công Cạn kiệt (Brute-force/Mask Attack)
    print("\n2. Tấn công Cạn kiệt (Dò từng ký tự - Dài 8 ký tự, gồm số và chữ cái):")
    print(f"\033[93mhashcat -m {mode} -a 3 {hash_value} ?a?a?a?a?a?a?a?a\033[0m")
    
    # 3. Tấn công Kết hợp (Rule-based Attack)
    print("\n3. Tấn công Kết hợp Rule (Dành cho mật khẩu phức tạp):")
    print(f"\033[95mhashcat -m {mode} -a 0 {hash_value} rockyou.txt -r rules/best64.rule\033[0m")
    
    print("\n" + "="*50 + "\n")

if __name__ == "__main__":
    if len(sys.argv) != 4:
        print("Lệnh chuẩn: python3 hashcat_gen.py <Loại_Hash> <Mã_Hash> <Tên_Mục_tiêu>")
        print("Ví dụ: python3 hashcat_gen.py MD5 5d41402abc4b2a76b9719d911017c592 shopee.vn")
        sys.exit(1)
        
    generate_hashcat_command(sys.argv[1], sys.argv[2], sys.argv[3])
