import socket
import ssl
import sys
import OpenSSL

def perform_tls_scan(target_ip, target_port):
    print(f'[*] Mở kết nối TLS thực tế đến {target_ip}:{target_port}...')
    try:
        context = ssl.create_default_context()
        context.check_hostname = False
        context.verify_mode = ssl.CERT_NONE
        
        # Thử ép các giao thức cũ/yếu để kiểm tra lỗ hổng downgrade
        try:
            context.options &= ~ssl.OP_NO_TLSv1
            context.options &= ~ssl.OP_NO_TLSv1_1
        except Exception:
            pass

        with socket.create_connection((target_ip, int(target_port)), timeout=5) as sock:
            with context.wrap_socket(sock, server_hostname=target_ip) as ssock:
                cert = ssock.getpeercert(binary_form=True)
                cipher = ssock.cipher()
                x509 = OpenSSL.crypto.load_certificate(OpenSSL.crypto.FILETYPE_ASN1, cert)

                print('[+] KẾT NỐI TLS THÀNH CÔNG.')
                print(f'[*] Cipher Suite hiện tại: {cipher[0]} (Version: {cipher[1]})')
                
                print('\n[*] THÔNG TIN CHỨNG CHỈ X509 THU ĐƯỢC:')
                subject = dict(x509.get_subject().get_components())
                issuer = dict(x509.get_issuer().get_components())
                
                print('  - Subject:')
                for k, v in subject.items():
                    print(f'    + {k.decode()}: {v.decode()}')
                    
                print('  - Issuer:')
                for k, v in issuer.items():
                    print(f'    + {k.decode()}: {v.decode()}')
                    
                print(f'  - Hết hạn: {x509.get_notAfter().decode()}')
                print(f'  - Thuật toán chữ ký: {x509.get_signature_algorithm().decode()}')

                # Kiểm tra khóa công khai
                pubkey = x509.get_pubkey()
                print(f'  - Kích thước khóa: {pubkey.bits()} bits')

                if pubkey.bits() < 2048:
                    print('\n[!] CẢNH BÁO: Kích thước khóa yếu (< 2048 bits).')

    except Exception as e:
        print(f'[-] Kết nối TLS thất bại hoặc mục tiêu đóng kết nối: {e}')

if __name__ == '__main__':
    if len(sys.argv) == 3:
        perform_tls_scan(sys.argv[1], sys.argv[2])
    else:
        print('Usage: python3 tls_enum.py <IP> <PORT>')
