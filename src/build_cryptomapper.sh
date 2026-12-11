#!/bin/bash
# free signals: https://194-242-56-10.sslip.io/m/gh

# Xóa màn hình cho sạch sẽ
clear

echo -e "\e[91m"
echo " ☠️ CRYPTOMAPPER AUTO-DEPLOYMENT PROTOCOL ☠️ "
echo -e "\e[0m"
echo -e "\e[93m[*] Bắt đầu quy trình tự động bơm vũ khí...\e[0m"
sleep 1

echo -e "\e[94m[>>>] BƯỚC 1: Rà soát và bẻ khóa hệ thống (Cập nhật Repo)...\e[0m"
sudo apt-get update -y

echo -e "\e[94m[>>>] BƯỚC 2: Cấy ghép Động cơ lõi (Python3 & Pip)...\e[0m"
sudo apt-get install python3 python3-pip -y

echo -e "\e[94m[>>>] BƯỚC 3: Bơm nọc độc thư viện (Shodan, Cryptography, Flask)...\e[0m"
# Dùng cờ --break-system-packages (nếu WSL bản mới) để ép cài đặt đè lên hệ thống
pip3 install shodan cryptography flask --break-system-packages 2>/dev/null || pip3 install shodan cryptography flask

echo -e "\e[94m[>>>] BƯỚC 4: Bẻ gãy giới hạn cấp quyền (chmod +x)...\e[0m"
chmod +x *.py

echo -e "\e[92m"
echo "================================================================"
echo "[+] QUÁ TRÌNH BƠM MÃ ĐỘC HOÀN TẤT!"
echo "[+] TẤT CẢ CÁC LÕI (1->6) ĐÃ ĐƯỢC LÊN ĐẠN."
echo "[+] GIAO DIỆN HACKER ĐÃ SẴN SÀNG."
echo "================================================================"
echo -e "\e[0m"
echo -e "Vũ khí đã nằm trong tay ngài. Hãy gõ: \e[91mpython3 main.py\e[0m để khai hỏa!"
