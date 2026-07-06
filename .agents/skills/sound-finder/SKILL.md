---
name: sound-finder
description: Tìm kiếm, tải xuống, tự động chuyển đổi định dạng và phân loại âm thanh (SFX, BGM) trực tiếp từ yêu cầu chat của người dùng, kèm theo lưu trữ metadata và quản lý bản quyền.
---

# Hướng dẫn sử dụng Skill: sound-finder (Tìm kiếm trực tiếp từ Chat)

Kỹ năng này giúp Agent nhận diện mô tả âm thanh trực tiếp từ hội thoại chat của người dùng (ví dụ: *"Tìm hộ mình tiếng nổ sấm sét"* hoặc *"Kiếm nhạc nền phong cách 8-bit"*), sau đó thực hiện tìm kiếm, tải về, chuyển đổi định dạng tối ưu cho Unity Engine và lưu vào thư mục dự án.

---

## Các bước thực hiện chi tiết cho Agent

### 0. Kiểm tra môi trường (Dependencies)
- Kiểm tra xem hệ thống đã cài đặt **Python 3**, **Node.js** và **ffmpeg** chưa.
- Nếu thiếu hoặc để chắc chắn, hãy chạy lệnh:
  ```bash
  bash .agents/skills/sound-finder/scripts/setup_dependencies.sh
  ```

### 1. Phân tích yêu cầu từ Chat và Tìm kiếm
- Lấy thông tin từ lời nhắn của người dùng trong chat:
  - Loại âm thanh cần tìm (SFX hay Music/BGM).
  - Tên/mô tả âm thanh (ví dụ: tiếng bước chân, tiếng click button).
  - Tựa game áp dụng (nếu có).
  - Độ ưu tiên (nếu có).
- Tìm kiếm trên internet (sử dụng trình duyệt hoặc search web) trên các nguồn chia sẻ miễn phí như OpenGameArt, FreeSound, Pixabay Audio, itch.io, GitHub.
- Lấy link tải trực tiếp (direct download URL) của file âm thanh tìm được. Ghi lại thông tin tác giả và giấy phép (CC0, CC-BY, v.v.).

### 2. Chạy script để tự động tải và chuyển đổi định dạng
Chạy script Python `process_audio.py` bằng terminal:
```bash
python3 .agents/skills/sound-finder/scripts/process_audio.py \
  --url "LINK_TAI_TRUCTIEP" \
  --type "sfx" \ # hoặc "music"
  --name "ten_file_viet_lien_khong_dau" \
  --game "Ten_Game" \
  --priority "High" \ # hoặc "Medium" / "Low"
  --license "CC0" \ # ví dụ CC0, CC-BY 3.0
  --author "Ten_Tac_Gia" \
  --description "Mo ta ngan gon ve am thanh"
```

### 3. Đồng bộ hóa vào danh sách yêu cầu (Tùy chọn)
- Nếu người dùng muốn lưu trữ tập trung, Agent có thể mở file [sound_requests.md](file:///Applications/_QuangLB/Workspace/Agent/gd_sound_finding/sound_requests.md) ở gốc thư mục và thêm một dòng mới đại diện cho âm thanh vừa tìm được.
- Đặt trạng thái của dòng đó là `Found`.
- Báo cáo lại cho người dùng về việc tải thành công và vị trí lưu file trong Unity.
