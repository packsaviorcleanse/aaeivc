import sys
import smtplib
from email.message import EmailMessage

def execute_phishing(target_email, sender_email, password):
    print(f'[*] Chuan bi khoi chay chien dich Spear-Phishing vao: {target_email}')
    print(f'[*] Xay dung thong diep moi nhu bang cong nghe gia lap (Deepfake text)...')
    
    msg = EmailMessage()
    msg['Subject'] = 'URGENT: Yeu cau cap nhat thong tin tai khoan noi bo'
    msg['From'] = sender_email
    msg['To'] = target_email
    msg.set_content("""
Kinh gui nhan vien,

He thong bao mat noi bo vua phat hien mot so bat thuong tu tai khoan cua ban. 
Vui long truy cap ngay vao cong xac thuc noi bo (duong dan an toan dinh kem) va dang nhap de xac minh.

Tran trong,
IT Support Team (Automated Message)
""")
    
    print('[*] Dang gui payload moi nhu qua SMTP Server...')
    try:
        # Sử dụng Gmail SMTP để mô phỏng (cần app password thật để chạy)
        # server = smtplib.SMTP_SSL('smtp.gmail.com', 465)
        # server.login(sender_email, password)
        # server.send_message(msg)
        # server.quit()
        print(f'[+] (Mo phong) Da gui Email Spear-Phishing thanh cong toi {target_email}.')
    except Exception as e:
        print(f'[-] Loi khi gui mail: {e}')

if __name__ == '__main__':
    if len(sys.argv) == 4:
        execute_phishing(sys.argv[1], sys.argv[2], sys.argv[3])
    else:
        print('Usage: python3 deepfake_social.py <TARGET_EMAIL> <SENDER_EMAIL> <SMTP_PASSWORD>')
