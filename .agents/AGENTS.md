# Quy tắc hoạt động của Agent trong dự án gd_sound_finding

Tài liệu này chứa các quy định bắt buộc đối với tất cả Agent hoạt động trong workspace này khi xử lý các công việc liên quan đến tìm kiếm và quản lý âm thanh (Sound effects - SFX và Background music - BGM).

---

## 1. Quy tắc Ngôn ngữ & Giao tiếp
- **Ngôn ngữ bắt buộc**: Sử dụng **tiếng Việt** trong giao tiếp với người dùng và viết tài liệu/báo cáo.
- **Thuật ngữ chuyên ngành**: Giữ nguyên các thuật ngữ tiếng Anh chuyên ngành (ví dụ: SFX, BGM, ffmpeg, metadata, Unity Assets, audio manifest, CC0, loop, stereo/mono, v.v.) để đảm bảo tính chính xác kỹ thuật.

---

## 2. Phân loại kỹ năng tìm kiếm (Skills Selection)
Agent có 2 kỹ năng riêng biệt để tìm kiếm âm thanh. Hãy chọn đúng kỹ năng tùy thuộc vào yêu cầu của người dùng:

1. **Khi người dùng yêu cầu trực tiếp trong chat (ví dụ: "Tìm tiếng bước chân...")**:
   - Sử dụng kỹ năng `sound-finder` (đọc hướng dẫn tại [.agents/skills/sound-finder/SKILL.md](file:///Applications/_QuangLB/Workspace/Agent/gd_sound_finding/.agents/skills/sound-finder/SKILL.md)).
   - Tìm kiếm trực tiếp dựa trên thông tin người dùng cung cấp trong chat, tải về, chuyển đổi định dạng và import vào Unity Assets.

2. **Khi người dùng yêu cầu quét danh sách từ file (ví dụ: "Xử lý danh sách sound trong file...")**:
   - Sử dụng kỹ năng `sound-finder-by-request` (đọc hướng dẫn tại [.agents/skills/sound-finder-by-request/SKILL.md](file:///Applications/_QuangLB/Workspace/Agent/gd_sound_finding/.agents/skills/sound-finder-by-request/SKILL.md)).
   - Đọc file [sound_requests.md](file:///Applications/_QuangLB/Workspace/Agent/gd_sound_finding/sound_requests.md) ở gốc thư mục, tìm các dòng có trạng thái `Pending` để xử lý hàng loạt và cập nhật trạng thái của chúng sau khi hoàn thành.

---

## 3. Quy trình chung khi tìm kiếm và xử lý âm thanh

### Tìm kiếm tài nguyên (Sound Finding)
- Chỉ tìm kiếm trên các nguồn chia sẻ miễn phí uy tín: OpenGameArt.org, Freesound.org, Pixabay Audio, itch.io, hoặc các repo GitHub công khai.
- **BẮT BUỘC**: Chỉ chọn các file có giấy phép (License) cho phép sử dụng miễn phí hoặc thương mại (như CC0, CC-BY, Public Domain, MIT). Tuyệt đối tránh xa các file có giấy phép hạn chế hoặc không rõ nguồn gốc.

### Tải và tự động chuyển đổi định dạng
- Sử dụng script trợ lý Python tại `.agents/skills/sound-finder/scripts/process_audio.py` để tải và xử lý.
- Script sẽ tự động:
  - Tải file từ URL.
  - Đo thời lượng âm thanh thực tế bằng `ffprobe`.
  - Chuyển đổi định dạng bằng `ffmpeg`: SFX chuyển sang `.wav` (PCM 16-bit), BGM/Music chuyển sang `.mp3` (hoặc `.ogg`).
  - Lưu vào thư mục Unity tương ứng dưới `Assets/Audio/SFX` hoặc `Assets/Audio/Music`.
  - Ghi nhận thông tin vào tệp manifest `Assets/Audio/audio_manifest.json`.

---

## 4. Quản lý Dependencies kịch bản
- Dự án yêu cầu hệ thống phải có **Python 3**, **Node.js**, **ffmpeg** và **ffprobe**.
- Trước khi chạy bất kỳ thao tác nào, Agent phải kiểm tra môi trường. Nếu phát hiện thiếu một trong các dependency trên, hãy chạy script cài đặt tự động:
  ```bash
  bash .agents/skills/sound-finder/scripts/setup_dependencies.sh
  ```
- Nếu chạy script trên gặp lỗi, Agent cần báo cho người dùng biết để hỗ trợ xử lý thủ công (ví dụ chạy: `brew install ffmpeg node` hoặc cài đặt Homebrew).

---

## 5. Quy trình tìm kiếm và quản lý Reference (Ảnh và Video)

### Phân loại kỹ năng tìm kiếm Reference (Skills Selection)
Agent có các kỹ năng chuyên biệt để tìm kiếm reference tùy thuộc vào loại tài nguyên yêu cầu:
1. **Khi tìm reference hiệu ứng (VFX), shader, hoặc điều phối chung**: Sử dụng `ref-effect-finding`.
2. **Khi tìm reference sprite, hoạt ảnh 2D, nhân vật 2D**: Sử dụng `2d-ref`.
3. **Khi tìm reference mô hình 3D, môi trường 3D**: Sử dụng `3d-ref`.
4. **Khi tìm reference giao diện, bố cục UI, icons**: Sử dụng `ui-ref`.

### Quy trình Nhập và Xuất dữ liệu
- **Yêu cầu đầu vào bắt buộc**:
  - **Mô tả chi tiết (Description)**: Mô tả cụ thể hiệu ứng, nhân vật hoặc UI cần tìm.
  - **Thể loại game (Genre)**: Ví dụ: RPG, Casual, FPS, MMORPG, Platformer...
  - **Phong cách Art (Art Style)**: Ví dụ: Stylized, Realistic, Pixel art, Chibi, Cartoon...
  - **Định dạng mong muốn (Format)**: Image, Video hoặc Cả hai.
### Quy trình Tìm kiếm & Trả kết quả
  1. **Quy tắc nguồn gốc (Quan trọng)**:
     - **Ưu tiên hàng đầu**: Sử dụng kỹ năng tương ứng để tìm kiếm trên các nguồn thực tế trực tuyến (YouTube, Pinterest, ArtStation, Behance, Dribbble, GameUI Database, Sketchfab).
     - **Chỉ sử dụng AI (`generate_image`)**: Khi yêu cầu cực kỳ đặc thù mà tìm kiếm thông thường không ra kết quả phù hợp, hoặc khi người dùng yêu cầu tạo concept độc quyền. Ghi rõ `AI Generated Concept (Antigravity)` tại link kết quả.
  2. Với kết quả video YouTube, bắt buộc phải tìm và cung cấp link chứa **timestamp giây cụ thể** nơi hiệu ứng/giao diện xuất hiện (ví dụ: `https://youtu.be/abc?t=45`).
  3. Trả lời kết quả trong chat trực quan kèm link hoặc preview hình ảnh/video.
  4. Tải file ảnh/video reference về thư mục tương ứng (`Assets/References/2D`, `Assets/References/3D` hoặc `Assets/References/UI`).
  5. Ghi nhận thông tin vào tệp manifest [ref_manifest.md](file:///Applications/_QuangLB/Workspace/Agent/gd_sound_finding/ref_manifest.md) ở gốc thư mục dự án dưới dạng bảng, bao gồm cả link gốc trực tuyến và đường dẫn tệp cục bộ (Local File Path).
