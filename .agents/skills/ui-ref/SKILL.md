---
name: ui-ref
description: Tìm kiếm reference cho giao diện người dùng (UI), bố cục (layout) và các biểu tượng (icons) trong game.
---

# Hướng dẫn sử dụng Skill: ui-ref (Tìm kiếm Reference UI)

Kỹ năng này được kích hoạt khi Game Designer yêu cầu tìm kiếm reference liên quan đến giao diện người dùng (UI), bố cục (layout) hoặc các icon trong game.

---

## Quy trình Thực hiện cho Agent

### 1. Thu thập Thông tin Đầu vào
- Xác nhận các thông tin:
  - **Mô tả chi tiết**: Ví dụ: "Giao diện hòm đồ (inventory)", "Bảng nâng cấp kỹ năng", "Hiệu ứng khi click nút bắt đầu".
  - **Thể loại game**: Ví dụ: Casual, RPG, Card Game, Strategy...
  - **Art Style**: Ví dụ: Flat design, Fantasy (gold/wood), Sci-Fi (neon/hud), Minimalist...
  - **Định dạng mong muốn**: Image (UI layout) hoặc Video (UI transition/motion).

### 2. Tìm kiếm trên các Nguồn Ưu tiên
- **Quy tắc nguồn gốc (Quan trọng)**:
  - **Ưu tiên hàng đầu**: Tìm kiếm hình ảnh/video thực tế từ internet thông qua các nguồn bên dưới để có hình ảnh thực tế từ các game khác.
  - **Chỉ sử dụng AI (`generate_image`)**: Khi yêu cầu cực kỳ đặc thù hoặc không tìm thấy kết quả phù hợp trên mạng. Ghi rõ nguồn là `AI Generated Concept (Antigravity)`.
- **GameUI Database** (gameuidatabase.com) & **Interface in Game** (interfaceingame.com): Đây là hai nguồn lưu trữ ảnh chụp màn hình UI game tốt nhất theo danh mục và thể loại game.
- **Behance** & **Dribbble**: Tìm kiếm concept UI của game và các hiệu ứng chuyển động UI (UI animation/motion). Từ khóa: `game UI [Thể loại]`, `game menu transition`.
- **Pinterest**: Tìm kiếm bằng từ khóa: `game UI layout [Art Style]`.
- **YouTube**:
  - Tìm kiếm gameplay walkthrough hoặc UI animation reel của game có phong cách tương tự.
  - **BẮT BUỘC**: Tìm kiếm giây cụ thể trong video nơi giao diện hoặc hiệu ứng chuyển động giao diện xuất hiện rõ nhất, đính kèm timestamp vào link YouTube (ví dụ: `&t=10s`).

### 3. Tải về và Lưu trữ Cục bộ
- Tải tệp hình ảnh hoặc video reference về thư mục: `Assets/References/UI/`.
- Đặt tên tệp chuẩn hóa: viết thường, không dấu, phân tách bằng dấu gạch dưới (ví dụ: `hom_do_ui_fantasy.png`).

### 4. Ghi nhận và Trả kết quả
- Trả lời trong chat trực quan kèm link và preview hình ảnh/video.
- Cập nhật thông tin vào tệp manifest [ref_manifest.md](file:///Applications/_QuangLB/Workspace/Agent/gd_sound_finding/ref_manifest.md) ở gốc thư mục dự án:
  ```markdown
  | [Ngày] | UI Effect | [Art Style] | [Mô tả yêu cầu] | [Ảnh/Video] | [Link kết quả] + [Đường dẫn cục bộ] | [Ghi chú] |
  ```

