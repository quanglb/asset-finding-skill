# Danh sách yêu cầu tìm kiếm âm thanh cho Game

Tệp này là nơi bạn (người dùng) định nghĩa các yêu cầu âm thanh. Agent sẽ quét tệp này, tìm các mục có trạng thái `Pending` (Đang chờ) hoặc `In Progress` (Đang thực hiện), tìm kiếm trên internet, tải về, chuyển đổi định dạng và phân loại tự động vào Unity.

## Thông tin tựa game chung
- **Tên game**: *[Điền tên game của bạn ở đây, ví dụ: Flappy Bird 3D]*
- **Phong cách âm thanh (Style/Genre)**: *[Ví dụ: 8-bit retro, realistic, orchestral, cartoonish]*

---

## Danh sách yêu cầu âm thanh

| ID Sound | Loại (SFX / Music) | Mô tả yêu cầu âm thanh | Thời lượng mong muốn | Độ ưu tiên (High / Medium / Low) | Trạng thái (Pending / Found / Skip) | Ghi chú / Link gợi ý |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `sfx_player_jump` | SFX | Tiếng nhân vật nhảy, âm thanh ngắn gọn, vui tươi hoạt họa | < 1.5s | High | Found | Đã tải và chuyển đổi sang [sfx_player_jump.wav](file:///Applications/_QuangLB/Workspace/Agent/gd_sound_finding/Assets/Audio/SFX/sfx_player_jump.wav) |
| `bgm_main_menu` | Music | Nhạc nền cho màn hình chính (Main Menu), tiết tấu nhẹ nhàng, lặp lại (loop) mượt mà | 1:00 - 2:00 | Medium | Pending | Thích hợp phong cách Chillout/Lofi |
| `sfx_explosion` | SFX | Tiếng nổ lớn khi chướng ngại vật bị phá hủy | 1s - 3s | High | Pending | Tiếng nổ trầm ấm, không chói tai |
| `sfx_cozy_click_1` | SFX | Soft cute bubble pop button click sound 1 | < 0.5s | Medium | Found | Đã tải & chuyển đổi sang [sfx_cozy_click_1.wav](file:///Applications/_QuangLB/Workspace/Agent/gd_sound_finding/Assets/Audio/SFX/sfx_cozy_click_1.wav) |
| `sfx_cozy_click_2` | SFX | Soft cute bubble pop button click sound 2 | < 0.5s | Medium | Found | Đã tải & chuyển đổi sang [sfx_cozy_click_2.wav](file:///Applications/_QuangLB/Workspace/Agent/gd_sound_finding/Assets/Audio/SFX/sfx_cozy_click_2.wav) |
| `sfx_cozy_click_3` | SFX | Soft cute bubble pop button click sound 3 | < 0.5s | Medium | Found | Đã tải & chuyển đổi sang [sfx_cozy_click_3.wav](file:///Applications/_QuangLB/Workspace/Agent/gd_sound_finding/Assets/Audio/SFX/sfx_cozy_click_3.wav) |

---

## Hướng dẫn cho người dùng:
1. Điền thêm các dòng mới vào bảng trên khi cần tìm sound mới.
2. Thiết lập trạng thái là `Pending`.
3. Yêu cầu Agent: *"Tìm kiếm các sound đang ở trạng thái Pending trong file sound_requests.md"*.
4. Sau khi Agent xử lý xong, Agent sẽ tự động cập nhật cột **Trạng thái** thành `Found`, lưu file vào Unity và ghi nhận vào manifest.
