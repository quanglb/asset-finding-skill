---
name: 2d-ref
description: Tìm kiếm reference cho sprite sheet, hoạt ảnh 2D, nhân vật 2D dựa trên mô tả, thể loại game và art style.
---

# Hướng dẫn sử dụng Skill: 2d-ref (Tìm kiếm Reference 2D)

Kỹ năng này được kích hoạt khi Game Designer yêu cầu tìm kiếm reference liên quan đến sprite sheets, hoạt cảnh 2D, hoặc thiết kế nhân vật 2D.

---

## Quy trình Thực hiện cho Agent

### 1. Thu thập Thông tin Đầu vào
- Xác nhận các thông tin:
  - **Mô tả chi tiết**: Ví dụ: "Hiệu ứng chém kiếm ánh sáng xanh lá", "Tiếng nổ khói đen pixel art".
  - **Thể loại game**: Ví dụ: Platformer, Metroidvania, Roguelike, Casual...
  - **Art Style**: Ví dụ: Pixel art, Stylized (vector), Hand-drawn, Chibi...
  - **Định dạng mong muốn**: Image (sprite sheets, concept art) hoặc Video (gameplay showcase).

### 2. Tìm kiếm trên các Nguồn Ưu tiên
- **Quy tắc nguồn gốc (Quan trọng)**:
  - **Ưu tiên hàng đầu**: Tìm kiếm hình ảnh/video thực tế từ internet thông qua các nguồn bên dưới để có hình ảnh thực tế từ các game khác.
  - **Chỉ sử dụng AI (`generate_image`)**: Khi yêu cầu cực kỳ đặc thù hoặc không tìm thấy kết quả phù hợp trên mạng. Ghi rõ nguồn là `AI Generated Concept (Antigravity)`.
- **Hình ảnh / Sprite Sheets**:
  - **Pinterest**: Tìm bằng từ khóa `[Art Style] 2D game [Mô tả] reference` hoặc `2D VFX sprite sheet`.
  - **OpenGameArt.org** / **itch.io**: Tìm kiếm các gói asset 2D miễn phí để lấy hình ảnh minh họa.
  - **Google Images**: Tìm kiếm sprite sheets hoặc hình ảnh concept.
- **Video (YouTube / TikTok)**:
  - Tìm kiếm bằng các cụm từ khóa: `2D VFX showcase [Art Style]`, `2D game effect [Mô tả] unity/godot`, `sprite animation sheet [Mô tả]`.
  - **BẮT BUỘC**: Tìm kiếm giây cụ thể trong video nơi hiệu ứng xuất hiện rõ nhất, đính kèm timestamp vào link YouTube (ví dụ: `&t=30s`).

### 3. Tải về và Lưu trữ Cục bộ
- Tải tệp hình ảnh (gif, png, sprite sheet) hoặc video reference về thư mục: `Assets/References/2D/`.
- Đặt tên tệp chuẩn hóa: viết thường, không dấu, phân tách bằng dấu gạch dưới (ví dụ: `gkiem_2d_stylized.png`).

### 4. Ghi nhận và Trả kết quả
- Trả lời trong chat trực quan kèm link và preview hình ảnh/video.
- Cập nhật thông tin vào tệp manifest [ref_manifest.md](file:///Applications/_QuangLB/Workspace/Agent/gd_sound_finding/ref_manifest.md) ở gốc thư mục dự án:
  ```markdown
  | [Ngày] | 2D Effect | [Art Style] | [Mô tả yêu cầu] | [Ảnh/Video] | [Link kết quả] + [Đường dẫn cục bộ] | [Ghi chú] |
  ```

