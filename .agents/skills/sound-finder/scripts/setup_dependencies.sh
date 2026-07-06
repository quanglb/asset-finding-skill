#!/bin/bash

# Script kiểm tra và tự động cài đặt Python, Node.js và ffmpeg trên macOS sử dụng Homebrew.

echo "=================================================="
echo "Bắt đầu kiểm tra môi trường và cài đặt dependencies..."
echo "=================================================="

# Hàm cài đặt Homebrew nếu chưa có
check_brew() {
    if ! command -v brew &> /dev/null; then
        echo "[CẢNH BÁO] Không tìm thấy Homebrew (brew)."
        echo "Homebrew là công cụ cần thiết để cài đặt các dependencies trên macOS."
        echo "Đang thử cài đặt Homebrew..."
        /bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
        
        # Thêm Homebrew vào PATH tạm thời cho session hiện tại
        if [ -f /opt/homebrew/bin/brew ]; then
            eval "$(/opt/homebrew/bin/brew shellenv)"
        elif [ -f /usr/local/bin/brew ]; then
            eval "$(/usr/local/bin/brew shellenv)"
        fi
    else
        echo "[OK] Homebrew đã được cài đặt."
    fi
}

# Kiểm tra Homebrew trước
check_brew

# Kiểm tra Python3
if ! command -v python3 &> /dev/null; then
    echo "[!] Không tìm thấy Python 3. Đang cài đặt qua Homebrew..."
    brew install python
    if [ $? -eq 0 ]; then
        echo "[OK] Đã cài đặt thành công Python 3."
    else
        echo "[LỖI] Cài đặt Python 3 thất bại!"
        exit 1
    fi
else
    echo "[OK] Python 3 đã được cài đặt: $(python3 --version)"
fi

# Kiểm tra Node.js
if ! command -v node &> /dev/null; then
    echo "[!] Không tìm thấy Node.js. Đang cài đặt qua Homebrew..."
    brew install node
    if [ $? -eq 0 ]; then
        echo "[OK] Đã cài đặt thành công Node.js."
    else
        echo "[LỖI] Cài đặt Node.js thất bại!"
        exit 1
    fi
else
    echo "[OK] Node.js đã được cài đặt: $(node --version)"
fi

# Kiểm tra ffmpeg & ffprobe
if ! command -v ffmpeg &> /dev/null || ! command -v ffprobe &> /dev/null; then
    echo "[!] Không tìm thấy ffmpeg hoặc ffprobe. Đang cài đặt qua Homebrew..."
    brew install ffmpeg
    if [ $? -eq 0 ]; then
        echo "[OK] Đã cài đặt thành công ffmpeg và ffprobe."
    else
        echo "[LỖI] Cài đặt ffmpeg thất bại!"
        exit 1
    fi
else
    echo "[OK] ffmpeg đã được cài đặt."
fi

echo "=================================================="
echo "[THÀNH CÔNG] Tất cả dependencies đã sẵn sàng để hoạt động!"
echo "=================================================="
exit 0
