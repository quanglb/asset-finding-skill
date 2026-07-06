---
name: 3d-ref
description: Tìm kiếm reference cho mô hình nhân vật 3D, môi trường 3D dựa trên mô tả, thể loại game và art style.
---

# Hướng dẫn sử dụng Skill: 3d-ref (Tìm kiếm Reference 3D)

Kỹ năng này được kích hoạt khi Game Designer yêu cầu tìm kiếm reference liên quan đến mô hình nhân vật 3D, môi trường 3D hoặc các asset 3D.

---

## Quy trình Thực hiện cho Agent

### 1. Thu thập Thông tin Đầu vào
- Xác nhận các thông tin:
  - **Mô tả chi tiết**: Ví dụ: "Hiệu ứng lửa cháy ma thuật xanh dương tỏa ra xung quanh", "Mô hình quái vật đá khổng lồ phong cách stylized".
  - **Thể loại game**: Ví dụ: Action RPG, FPS, Hack and Slash...
  - **Art Style**: Ví dụ: Stylized, Realistic, Low-poly, Anime...
  - **Định dạng mong muốn**: Image (concept art, render) hoặc Video (gameplay, VFX reel).

### 2. Tìm kiếm trên các Nguồn Ưu tiên
- **Quy tắc nguồn gốc (Quan trọng)**:
  - **Ưu tiên hàng đầu**: Tìm kiếm hình ảnh/video thực tế từ internet thông qua các nguồn bên dưới để có hình ảnh thực tế từ các game khác.
  - **Chỉ sử dụng AI (`generate_image`)**: Khi yêu cầu cực kỳ đặc thù hoặc không tìm thấy kết quả phù hợp trên mạng. Ghi rõ nguồn là `AI Generated Concept (Antigravity)`.
- **ArtStation**: Tìm kiếm các tác phẩm của các nghệ sĩ VFX game. Sử dụng từ khóa: `3D game VFX [Mô tả]` hoặc `Stylized 3D Character [Mô tả]`.
- **Sketchfab**: Tìm kiếm mô hình 3D có thể xoay 360 độ trực quan. Sử dụng từ khóa phù hợp.
- **YouTube**:
  - Tìm kiếm showreel của các nghệ sĩ VFX (VFX Reel), các video hướng dẫn làm effect trên Unity/Unreal Engine.
  - Từ khóa: `3D VFX [Mô tả] unity/unreal`, `Stylized game VFX showreel [Mô tả]`.
  - **BẮT BUỘC**: Tìm kiếm giây cụ thể trong video nơi hiệu ứng xuất hiện rõ nhất, đính kèm timestamp vào link YouTube (ví dụ: `&t=1m15s`).

### 3. Tải về và Lưu trữ Cục bộ
- Tải tệp hình ảnh hoặc video reference về thư mục: `Assets/References/3D/`.
- Đặt tên tệp chuẩn hóa: viết thường, không dấu, phân tách bằng dấu gạch dưới (ví dụ: `lua_ma_thuat_3d.png`).

### 4. Ghi nhận và Trả kết quả
- Trả lời trong chat trực quan kèm link và preview hình ảnh/video.
- Cập nhật thông tin vào tệp manifest [ref_manifest.md](file:///Applications/_QuangLB/Workspace/Agent/gd_sound_finding/ref_manifest.md) ở gốc thư mục dự án:
  ```markdown
  | [Ngày] | 3D Effect | [Art Style] | [Mô tả yêu cầu] | [Ảnh/Video] | [Link kết quả] + [Đường dẫn cục bộ] | [Ghi chú] |
  ```

