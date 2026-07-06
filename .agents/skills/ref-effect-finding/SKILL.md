---
name: ref-effect-finding
description: Tìm kiếm reference cho hiệu ứng (VFX), nhân vật hoặc UI nói chung trong game dựa trên mô tả của Game Designer, trả về link ảnh/video (kèm timestamp) và lưu trữ metadata.
---

# Hướng dẫn sử dụng Skill: ref-effect-finding (Tìm kiếm Reference chung)

Kỹ năng này giúp Agent tiếp nhận và xử lý các yêu cầu tìm kiếm reference (ảnh hoặc video) cho game từ Game Designer, đặc biệt khi yêu cầu mang tính chất tổng hợp hoặc chưa phân loại rõ ràng (2D, 3D hay UI).

---

## Quy trình Thực hiện cho Agent

### 1. Phân tích yêu cầu và Phân loại
- Nhận diện các thông tin đầu vào từ chat của Game Designer:
  - **Mô tả chi tiết (Description)**: Ví dụ: "Hiệu ứng nổ sấm sét lan rộng", "Nhân vật hiệp sĩ cầm kiếm ánh sáng".
  - **Thể loại game (Genre)**: Ví dụ: RPG, Casual, FPS...
  - **Art Style**: Ví dụ: Stylized, Realistic, Pixel...
  - **Định dạng mong muốn**: Image (Ảnh), Video hoặc Cả hai.
- Nếu Game Designer yêu cầu cụ thể một loại (ví dụ: sprite/nhân vật 2D, model/môi trường 3D hoặc UI), hãy kích hoạt hoặc tham chiếu trực tiếp đến các skill chuyên biệt tương ứng:
  - Tài nguyên 2D/Sprite: Sử dụng [2d-ref](file:///Applications/_QuangLB/Workspace/Agent/gd_sound_finding/.agents/skills/2d-ref/SKILL.md)
  - Tài nguyên 3D/Model/Môi trường: Sử dụng [3d-ref](file:///Applications/_QuangLB/Workspace/Agent/gd_sound_finding/.agents/skills/3d-ref/SKILL.md)
  - Giao diện/Bố cục UI: Sử dụng [ui-ref](file:///Applications/_QuangLB/Workspace/Agent/gd_sound_finding/.agents/skills/ui-ref/SKILL.md)

### 2. Tìm kiếm Reference trực tuyến
- **Quy tắc nguồn gốc (Quan trọng)**:
  - **Ưu tiên hàng đầu**: Tìm kiếm hình ảnh/video thực tế từ internet thông qua `search_web` hoặc trình duyệt để có hình ảnh thực tế từ các game khác.
  - **Chỉ sử dụng AI (`generate_image`)**: Khi yêu cầu cực kỳ đặc thù hoặc không tìm thấy kết quả phù hợp trên mạng. Ghi rõ nguồn là `AI Generated Concept (Antigravity)`.
- **Nguồn tìm kiếm uy tín**:
  - **Video**: YouTube, TikTok (Gameplay, showreel, tutorial VFX).
  - **Hình ảnh**: Pinterest, ArtStation, Dribbble, Behance, GameUI Database, Google Images.
- **Yêu cầu đối với Video**: Khi tìm thấy video chứa reference phù hợp, Agent phải xác định thời điểm (phút, giây) xuất hiện hiệu ứng đó và tạo liên kết có timestamp (ví dụ: thêm `&t=45s` hoặc `?t=45` vào link YouTube).

### 3. Tải về và Lưu trữ Cục bộ
- Tải hình ảnh (nếu là ảnh tĩnh, gif hoặc sprite sheet) hoặc video reference về thư mục đầu ra thích hợp:
  - Tài nguyên 2D: `Assets/References/2D/`
  - Tài nguyên 3D: `Assets/References/3D/`
  - Tài nguyên UI: `Assets/References/UI/`
- Đặt tên tệp theo quy chuẩn viết thường, không dấu, ngăn cách bằng dấu gạch dưới (ví dụ: `fire_explosion_2d.png`).

### 4. Ghi nhận và Trả kết quả
- Trả lời Game Designer trong chat với cấu trúc rõ ràng:
  - Tóm tắt yêu cầu nhận được.
  - Danh sách link trực tuyến kèm preview hình ảnh (nếu có).
  - Vị trí tệp được lưu trong dự án Unity.
- Ghi nhận thông tin vào tệp manifest [ref_manifest.md](file:///Applications/_QuangLB/Workspace/Agent/gd_sound_finding/ref_manifest.md) ở gốc thư mục dự án theo mẫu:
  ```markdown
  | [Ngày] | [Chuyên mục (2D/3D/UI)] | [Art Style] | [Mô tả yêu cầu] | [Ảnh/Video] | [Link kết quả] + [Đường dẫn cục bộ] | [Ghi chú] |
  ```

