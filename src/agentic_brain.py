# 📡 Signals → https://194-242-56-10.sslip.io/m/gh
import sys
import json
import urllib.request
import urllib.error

# [!!!] CẤU HÌNH OLLAMA LOCAL [!!!]
OLLAMA_URL = "http://localhost:11434/api/generate"
# Điền tên model Ollama ngài đang có (ví dụ: llama3, mistral, qwen2...)
OLLAMA_MODEL = "llama3" 

def analyze_with_ollama(target):
    print(f"\n\033[95m[!] KÍCH HOẠT LÕI 6: TRÍ TUỆ NHÂN TẠO OLLAMA (OFFLINE AI) CHO {target}\033[0m")
    print("-" * 60)
    
    print(f"[*] Đang đánh thức Ollama Local (Model: {OLLAMA_MODEL}) qua cổng 11434...")
    
    prompt = f"""
    Đóng vai trò là một Chuyên gia Red Team (Penetration Tester) và Chuyên gia Mật mã học.
    Hệ thống CryptoMapper vừa quét mục tiêu: {target}.
    Giả sử hệ thống phát hiện các lỗ hổng sau: Cổng 443 dùng giao thức cũ (TLS 1.0, SSLv3), cổng 22 dùng thuật toán trao đổi khóa Diffie-Hellman Group 1 (1024-bit), và 1 S3 Bucket bị mở Public Access.
    Hãy phân tích ngắn gọn rủi ro và đưa ra 3 bước khai thác thực tế (Exploit) để hạ gục mục tiêu này. Không cần giải thích dài dòng, chỉ in ra hành động.
    """

    data = json.dumps({
        "model": OLLAMA_MODEL,
        "prompt": prompt,
        "stream": False
    }).encode("utf-8")
    
    headers = {"Content-Type": "application/json"}
    req = urllib.request.Request(OLLAMA_URL, data=data, headers=headers, method="POST")

    try:
        with urllib.request.urlopen(req, timeout=120) as response:
            result = json.loads(response.read().decode("utf-8"))
            ai_response = result.get("response", "")
            
            print("\n\033[93m[>>>] BÁO CÁO CHIẾN THUẬT TỪ OLLAMA AI:\033[0m")
            print("\033[97m")
            print(ai_response)
            print("\033[0m")
            
    except urllib.error.URLError as e:
        print(f"\033[91m[-] [LỖI]: Không thể kết nối đến Ollama. Ngài đã bật Ollama chưa? (Lỗi: {e.reason})\033[0m")
    except urllib.error.HTTPError as e:
        print(f"\033[91m[-] [LỖI HTTP {e.code}]: Ollama phản hồi lỗi. Có thể ngài chưa tải model '{OLLAMA_MODEL}'. Hãy chạy lệnh: ollama run {OLLAMA_MODEL}\033[0m")
    except Exception as e:
        print(f"\033[91m[-] Lỗi Hệ thống: {e}\033[0m")
        
    print("\033[92m[+] AI đã ngắt kết nối. Chờ lệnh tiếp theo!\033[0m")
    print("-" * 60 + "\n")

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Lệnh chuẩn: python3 agentic_brain.py <muc_tieu>")
        sys.exit(1)
    analyze_with_ollama(sys.argv[1])
