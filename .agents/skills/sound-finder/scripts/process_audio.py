#!/usr/bin/env python3
import os
import sys
import json
import argparse
import subprocess
import urllib.request
from datetime import datetime

def check_dependencies():
    """Kiểm tra xem ffmpeg và ffprobe có được cài đặt hay không."""
    ffmpeg_ok = True
    ffprobe_ok = True

    try:
        subprocess.run(["ffmpeg", "-version"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    except FileNotFoundError:
        ffmpeg_ok = False

    try:
        subprocess.run(["ffprobe", "-version"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    except FileNotFoundError:
        ffprobe_ok = False

    if not ffmpeg_ok or not ffprobe_ok:
        print("[LỖI] Thiếu công cụ hỗ trợ xử lý âm thanh!")
        print("Vui lòng cài đặt ffmpeg và ffprobe bằng cách chạy lệnh sau trên macOS:")
        print("  brew install ffmpeg")
        print("Hoặc tải xuống từ trang chủ ffmpeg nếu dùng hệ điều hành khác.")
        sys.exit(1)

def get_audio_duration(file_path):
    """Sử dụng ffprobe để lấy thời lượng thực tế của file âm thanh (đơn vị: giây)."""
    try:
        cmd = [
            "ffprobe", "-v", "error", 
            "-show_entries", "format=duration", 
            "-of", "default=noprint_wrappers=1:nokey=1", 
            file_path
        ]
        result = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, check=True)
        duration_sec = float(result.stdout.strip())
        return duration_sec
    except Exception as e:
        print(f"[CẢNH BÁO] Không thể đo thời lượng âm thanh bằng ffprobe: {e}")
        return 0.0

def format_duration(seconds):
    """Định dạng số giây thành chuỗi thời lượng dễ đọc (ví dụ: 1.5s hoặc 2m 14s)."""
    if seconds <= 0:
        return "N/A"
    if seconds < 60:
        return f"{seconds:.1f}s"
    minutes = int(seconds // 60)
    remaining_seconds = seconds % 60
    return f"{minutes}m {int(remaining_seconds)}s"

def download_file(url, dest_path):
    """Tải file từ URL về đường dẫn chỉ định."""
    print(f"Đang tải âm thanh từ: {url}...")
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/58.0.3029.110 Safari/537.3'
    }
    req = urllib.request.Request(url, headers=headers)
    
    with urllib.request.urlopen(req) as response, open(dest_path, 'wb') as out_file:
        out_file.write(response.read())
    print("Tải thành công!")

def convert_audio(input_path, output_path, audio_type):
    """Chuyển đổi file âm thanh sang định dạng tối ưu bằng ffmpeg."""
    print(f"Đang chuyển đổi định dạng và tối ưu hóa file cho Unity...")
    
    # Thiết lập tham số ffmpeg tối ưu cho Unity:
    # SFX: WAV PCM 16-bit
    # Music: MP3 44100Hz 192k (hoặc OGG)
    if audio_type == "sfx":
        # wav pcm 16-bit
        cmd = ["ffmpeg", "-y", "-i", input_path, "-acodec", "pcm_s16le", output_path]
    else:
        # mp3 192k stereo
        cmd = ["ffmpeg", "-y", "-i", input_path, "-codec:a", "libmp3lame", "-b:a", "192k", output_path]
        
    try:
        subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=True)
        print(f"Đã xuất file thành công tại: {output_path}")
    except subprocess.CalledProcessError as e:
        print(f"[LỖI] Lỗi xảy ra khi chạy ffmpeg: {e.stderr.decode('utf-8', errors='ignore')}")
        sys.exit(1)

def update_manifest(manifest_path, entry):
    """Cập nhật thông tin sound vào file audio_manifest.json."""
    manifest_data = []
    
    if os.path.exists(manifest_path):
        try:
            with open(manifest_path, 'r', encoding='utf-8') as f:
                manifest_data = json.load(f)
                if not isinstance(manifest_data, list):
                    manifest_data = []
        except Exception as e:
            print(f"[CẢNH BÁO] File manifest hiện tại bị lỗi đọc, sẽ tạo mới: {e}")
            manifest_data = []
            
    # Kiểm tra xem ID đã tồn tại chưa để ghi đè hoặc thêm mới
    existing_index = -1
    for i, item in enumerate(manifest_data):
        if item.get("id") == entry["id"]:
            existing_index = i
            break
            
    if existing_index >= 0:
        manifest_data[existing_index] = entry
        print(f"Đã cập nhật thông tin cho ID '{entry['id']}' trong file manifest.")
    else:
        manifest_data.append(entry)
        print(f"Đã thêm mới thông tin cho ID '{entry['id']}' vào file manifest.")
        
    with open(manifest_path, 'w', encoding='utf-8') as f:
        json.dump(manifest_data, f, ensure_ascii=False, indent=2)

def main():
    parser = argparse.ArgumentParser(description="Tự động tải, chuyển đổi định dạng và quản lý âm thanh cho Unity.")
    parser.add_argument("--url", required=True, help="Link tải trực tiếp file âm thanh.")
    parser.add_argument("--type", required=True, choices=["sfx", "music"], help="Kiểu âm thanh (sfx hoặc music).")
    parser.add_argument("--name", required=True, help="Tên file đích trong Unity (không cần đuôi file).")
    parser.add_argument("--game", default="Chưa xác định", help="Tên tựa game áp dụng.")
    parser.add_argument("--priority", default="Medium", help="Độ ưu tiên của sound (High/Medium/Low).")
    parser.add_argument("--license", required=True, help="Giấy phép bản quyền (ví dụ: CC0, CC-BY 3.0, Public Domain).")
    parser.add_argument("--author", required=True, help="Tác giả / Nguồn của âm thanh.")
    parser.add_argument("--description", default="", help="Mô tả về âm thanh.")
    parser.add_argument("--dest", default="Assets", help="Đường dẫn thư mục chứa Assets của Unity.")
    
    args = parser.parse_args()
    
    # 1. Kiểm tra môi trường hệ thống
    check_dependencies()
    
    # 2. Thiết lập thư mục đầu ra
    audio_root = os.path.join(args.dest, "Audio")
    sfx_dir = os.path.join(audio_root, "SFX")
    music_dir = os.path.join(audio_root, "Music")
    
    os.makedirs(sfx_dir, exist_ok=True)
    os.makedirs(music_dir, exist_ok=True)
    
    # Xác định đường dẫn file đích
    ext = ".wav" if args.type == "sfx" else ".mp3"
    target_dir = sfx_dir if args.type == "sfx" else music_dir
    output_filename = f"{args.name}{ext}"
    output_path = os.path.join(target_dir, output_filename)
    
    # 3. Tạo file tạm để lưu trữ tải về
    temp_dir = os.path.join(".agents", "skills", "sound-finder", "temp")
    os.makedirs(temp_dir, exist_ok=True)
    temp_input_path = os.path.join(temp_dir, f"temp_download_{datetime.now().timestamp()}{os.path.splitext(args.url)[1] or ext}")
    
    try:
        # 4. Tải file từ internet
        download_file(args.url, temp_input_path)
        
        # 5. Đo thời lượng thực tế của file tạm
        duration_sec = get_audio_duration(temp_input_path)
        duration_formatted = format_duration(duration_sec)
        
        # 6. Chuyển đổi định dạng sang file đích
        convert_audio(temp_input_path, output_path, args.type)
        
        # 7. Cập nhật thông tin vào manifest
        relative_file_path = os.path.relpath(output_path, os.getcwd())
        manifest_path = os.path.join(audio_root, "audio_manifest.json")
        
        manifest_entry = {
            "id": args.name,
            "type": args.type,
            "file_name": output_filename,
            "file_path": relative_file_path,
            "game": args.game,
            "description": args.description,
            "duration_seconds": round(duration_sec, 2),
            "duration_formatted": duration_formatted,
            "priority": args.priority,
            "source_url": args.url,
            "author": args.author,
            "license": args.license,
            "date_added": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        
        update_manifest(manifest_path, manifest_entry)
        print(f"\n[THÀNH CÔNG] Đã import file '{output_filename}' ({duration_formatted}) vào Unity!")
        print(f"Thông tin đã được ghi nhận trong file manifest: {manifest_path}")
        
    finally:
        # Dọn dẹp file tạm
        if os.path.exists(temp_input_path):
            os.remove(temp_input_path)

if __name__ == "__main__":
    main()
