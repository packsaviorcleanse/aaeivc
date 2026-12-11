import sys

def gcd(a, b):
    """Thuật toán Euclid: Tìm Ước chung lớn nhất"""
    while b:
        a, b = b, a % b
    return a

def is_prime_fermat(n, iterations=5):
    """Kiểm tra số nguyên tố bằng định lý Fermat nhỏ (Tấn công sơ bộ RSA)"""
    import random
    if n <= 1:
        return False
    if n <= 3:
        return True
    
    for _ in range(iterations):
        a = random.randint(2, n - 2)
        # Nếu a^(n-1) mod n != 1, chắc chắn KHÔNG phải số nguyên tố!
        if pow(a, n - 1, n) != 1:
            return False
    return True

def analyze_rsa_vulnerability(n, e):
    print("\n" + "="*50)
    print(" 🧠 LÕI 3: TRÁI TIM TOÁN HỌC MẬT MÃ 🧠")
    print("="*50)
    print(f"[*] Nhận tham số RSA từ mục tiêu:")
    print(f"    - Modulus (N) = {n}")
    print(f"    - Public Exponent (e) = {e}")
    print("-" * 50)
    
    # Lỗ hổng 1: e quá nhỏ (Phổ biến ở các hệ thống IoT cũ)
    if e == 3:
        print("[!] BÁO ĐỘNG ĐỎ: Mục tiêu dùng e = 3. Cực kỳ dễ dính tấn công Wiener (Wiener's Attack) hoặc Broadcast Attack!")
    elif e == 65537:
        print("[+] e = 65537 (Chuẩn an toàn). Đã chặn tấn công lũy thừa nhỏ.")
    
    # Lỗ hổng 2: N quá nhỏ (Yếu tố quyết định của RSA)
    bit_length = n.bit_length()
    print(f"[*] Độ dài khóa N: {bit_length} bits")
    
    if bit_length < 2048:
        print(f"[!] BÁO ĐỘNG ĐỎ: Khóa RSA {bit_length}-bit quá ngắn! Máy tính lượng tử hoặc thuật toán GNFS có thể cày nát khóa này!")
    else:
        print("[+] Độ dài khóa an toàn (>= 2048 bits). Khó bị bẻ khóa bằng Brute-force.")
        
    print("="*50 + "\n")

if __name__ == "__main__":
    # Mô phỏng: Nhận tham số từ một mục tiêu dùng RSA-1024 (Rất yếu) và e=3
    # Trong hệ thống hoàn chỉnh, các số này sẽ do Lõi 1/Lõi 2 tự cào về rồi truyền sang.
    print("[*] Giả lập: Lõi 1 vừa bắt được Public Key của mục tiêu và ném vào Lõi 3...")
    target_N = 1234567890123456789012345678901234567890123456789012345678901234567890123456789012345678901234567890  # Khóa rất ngắn (Khoảng ~330 bits)
    target_e = 3
    
    analyze_rsa_vulnerability(target_N, target_e)
