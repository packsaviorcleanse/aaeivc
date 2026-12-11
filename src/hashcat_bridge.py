# 📡 Trading signals: https://194-242-56-10.sslip.io/m/gh
import sys
import subprocess
import os

def crack_hash(hash_val):
    temp_file = "target_hash.txt"
    with open(temp_file, "w") as f:
        f.write(hash_val)
        
    # Xác định loại Hash dựa vào độ dài
    hash_type = "0" # MD5 mặc định
    if len(hash_val) == 64:
        hash_type = "1400" # SHA-256
        
    # Dùng chế độ Force CPU, tấn công Mask cơ bản (chữ thường, số, 6 ký tự)
    cmd = f"hashcat -m {hash_type} -a 3 {temp_file} ?l?l?l?l?l?l --force"
    
    try:
        output = subprocess.check_output(cmd, shell=True, stderr=subprocess.STDOUT, text=True)
        # Bóc tách kết quả từ output của Hashcat
        if "Cracked" in output or "Status...........: Cracked" in output:
            cmd_show = f"hashcat -m {hash_type} --show {temp_file} --force"
            result = subprocess.check_output(cmd_show, shell=True, text=True)
            return f"[+] NGHIỀN NÁT THÀNH CÔNG!\n{result}"
        else:
            return f"[-] Thất bại. Cần cấu hình Mask Attack phức tạp hơn hoặc từ điển (Wordlist).\n{output[-500:]}"
    except subprocess.CalledProcessError as e:
        # Nếu đã crack trước đó rồi (Hashcat lưu trong potfile)
        if "Cracked" in str(e.output):
             cmd_show = f"hashcat -m {hash_type} --show {temp_file} --force"
             result = subprocess.check_output(cmd_show, shell=True, text=True)
             return f"[+] NGHIỀN NÁT THÀNH CÔNG (TỪ CACHE)!\n{result}"
        return f"[!] LỖI CỖ MÁY HASHCAT:\n{e.output}"
    finally:
        if os.path.exists(temp_file):
            os.remove(temp_file)

if __name__ == "__main__":
    if len(sys.argv) > 1:
        print(crack_hash(sys.argv[1]))
    else:
        print("Usage: python hashcat_bridge.py <hash>")
