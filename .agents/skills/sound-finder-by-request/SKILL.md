---
name: sound-finder-by-request
description: Quét file sound_requests.md, tự động tìm kiếm, tải xuống, chuyển đổi định dạng và phân loại âm thanh (SFX, BGM) cho Unity, cập nhật trạng thái trong file yêu cầu.
---

# Hướng dẫn sử dụng Skill: sound-finder-by-request (Tìm kiếm qua File yêu cầu)

Kỹ năng này giúp Agent tự động hóa việc đọc danh sách yêu cầu âm thanh từ file [sound_requests.md](file:///Applications/_QuangLB/Workspace/Agent/gd_sound_finding/sound_requests.md) ở gốc thư mục dự án, sau đó thực hiện tìm kiếm, tải về và chuyển đổi định dạng hàng loạt cho tất cả các yêu cầu đang chờ (`Pending`).

---

## Các bước thực hiện chi tiết cho Agent

### 0. Kiểm tra môi trường (Dependencies)
- Kiểm tra xem hệ thống đã cài đặt **Python 3**, **Node.js** và **ffmpeg** chưa.
- Nếu thiếu hoặc để chắc chắn, hãy chạy lệnh:
  ```bash
  bash .agents/skills/sound-finder/scripts/setup_dependencies.sh
  ```

### 1. Đọc và lọc danh sách yêu cầu
- Mở và đọc nội dung tệp [sound_requests.md](file:///Applications/_QuangLB/Workspace/Agent/gd_sound_finding/sound_requests.md).
- Lọc ra các dòng trong bảng danh sách có cột **Trạng thái** là `Pending` (hoặc `In Progress`).
- Sắp xếp thứ tự ưu tiên xử lý: Ưu tiên các dòng có độ ưu tiên là `High` trước, sau đó tới `Medium` và `Low`.

### 2. Thực hiện tìm kiếm từng âm thanh
Với mỗi yêu cầu đang chờ:
1. Đọc thông tin: **ID Sound**, **Loại** (SFX hay Music), **Mô tả yêu cầu**, **Thời lượng mong muốn**, **Tên game** (phía trên tiêu đề chung của file).
2. Sử dụng trình duyệt hoặc công cụ tìm kiếm web để tìm tệp âm thanh tương ứng trên các trang miễn phí (OpenGameArt, FreeSound, Pixabay Audio, itch.io, GitHub).
3. Đảm bảo giấy phép bản quyền hợp lệ (ưu tiên CC0, CC-BY, Public Domain).
4. Lấy link tải trực tiếp (direct download URL) của file âm thanh.

### 3. Tải và chuyển đổi định dạng qua script
Chạy script Python `process_audio.py` bằng terminal để xử lý:
```bash
python3 .agents/skills/sound-finder/scripts/process_audio.py \
  --url "LINK_TAI_TRUCTIEP" \
  --type "LOAI_SFX_HOAC_MUSIC" \
  --name "ID_SOUND" \
  --game "TEN_GAME_TIENG_VIET" \
  --priority "DO_UU_TIEN" \
  --license "GIAY_PHEP" \
  --author "TAC_GIA" \
  --description "MO_TA"
```

### 4. Cập nhật trạng thái trong `sound_requests.md`
Sau khi tải và chuyển đổi thành công mỗi file:
- Mở lại file [sound_requests.md](file:///Applications/_QuangLB/Workspace/Agent/gd_sound_finding/sound_requests.md).
- Cập nhật cột **Trạng thái** từ `Pending` thành `Found`.
- Điền đường dẫn file Unity thực tế đã lưu và tên file (ví dụ: `Assets/Audio/SFX/sfx_player_jump.wav`) vào cột **Ghi chú / Link gợi ý**.

### 5. Báo cáo hoàn thành
- Sau khi xử lý hết danh sách, thông báo cho người dùng biết những yêu cầu nào đã được giải quyết thành công và hiển thị tóm tắt danh sách file mới được thêm vào Unity.
