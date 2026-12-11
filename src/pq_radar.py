import sys
import subprocess

def scan_pq(target):
    cmd = f"nmap -p 443 --script ssl-enum-ciphers {target}"
    try:
        output = subprocess.check_output(cmd, shell=True, stderr=subprocess.STDOUT, text=True)
        if "TLSv1.3" in output:
            if "kyber" in output.lower() or "dilithium" in output.lower():
                return f"[+] {target} ĐÃ TÍCH HỢP MẬT MÃ HẬU LƯỢNG TỬ (Kyber/Dilithium)!\n{output[:500]}"
            else:
                return f"[-] {target} Hỗ trợ TLS 1.3 nhưng CHƯA thấy dấu hiệu của Mật mã Hậu Lượng tử.\nNguy cơ: Harvest Now, Decrypt Later (Thu thập bây giờ, Lượng tử giải mã sau)."
        else:
            return f"[-] {target} Không hỗ trợ TLS 1.3. Hạ tầng quá cũ kỹ!"
    except Exception as e:
        return f"[!] Lỗi khi quét Hậu Lượng tử: {str(e)}"

if __name__ == "__main__":
    if len(sys.argv) > 1:
        print(scan_pq(sys.argv[1]))
    else:
        print("Usage: python pq_radar.py target")
