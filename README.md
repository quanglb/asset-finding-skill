# Bộ Công Cụ Tìm Kiếm & Quản Lý Tài Nguyên Game (gd_sound_finding)

Dự án này cung cấp một framework tích hợp hỗ trợ các AI Agent (và nhà phát triển) tự động hóa quy trình tìm kiếm, tải xuống, tối ưu hóa định dạng và phân loại các tài nguyên âm thanh (SFX, BGM) cũng như hình ảnh/video tham khảo (References - 2D, 3D, UI) phục vụ cho quá trình thiết kế và phát triển game trên Unity Engine.

---

## 📂 Cấu trúc Thư mục Dự án

```text
├── .agents/                               # Cấu hình và kỹ năng của AI Agent
│   ├── AGENTS.md                          # Quy tắc hoạt động bắt buộc của Agent
│   └── skills/                            # Các kỹ năng chuyên biệt của Agent
│       ├── sound-finder/                  # Tìm kiếm âm thanh trực tiếp từ chat
│       │   ├── SKILL.md                   # Hướng dẫn chi tiết kỹ năng sound-finder
│       │   ├── scripts/
│       │   │   ├── process_audio.py       # Script Python tải, đo và convert audio
│       │   │   └── setup_dependencies.sh  # Script cài đặt các dependencies trên macOS
│       │   └── temp/                      # Thư mục tạm trong quá trình xử lý audio
│       ├── sound-finder-by-request/       # Quét & xử lý yêu cầu hàng loạt từ file
│       │   └── SKILL.md                   # Hướng dẫn kỹ năng sound-finder-by-request
│       ├── ref-effect-finding/            # Tìm kiếm reference chung (VFX, Shader...)
│       │   └── SKILL.md
│       ├── 2d-ref/                        # Tìm kiếm reference 2D (Sprite, Animation...)
│       │   └── SKILL.md
│       ├── 3d-ref/                        # Tìm kiếm reference 3D (Model, Environment...)
│       │   └── SKILL.md
│       └── ui-ref/                        # Tìm kiếm reference UI (Layout, Icon...)
│           └── SKILL.md
├── Assets/                                # Thư mục chứa tài nguyên game (import trực tiếp vào Unity)
│   ├── Audio/                             # Tài nguyên âm thanh
│   │   ├── SFX/                           # Chứa các file Sound Effects (.wav)
│   │   ├── Music/                         # Chứa các file Background Music (.mp3)
│   │   └── audio_manifest.json            # File lưu trữ metadata của tất cả âm thanh đã tải
│   └── References/                        # Thư mục lưu trữ hình ảnh/video tham khảo
│       ├── 2D/                            # Ref cho sprite, nhân vật, animation 2D
│       ├── 3D/                            # Ref cho mô hình 3D, môi trường 3D
│       └── UI/                            # Ref cho bố cục giao diện, biểu tượng
├── sound_requests.md                      # Bảng danh sách yêu cầu âm thanh từ người dùng
├── ref_manifest.md                        # Bảng lưu trữ kết quả và metadata của các references đã tìm
└── README.md                              # Hướng dẫn sử dụng dự án (Tài liệu này)
```

---

## 🛠️ Cài đặt Môi trường & Dependencies

Để chạy các script tải và chuyển đổi định dạng âm thanh, hệ thống cần được cài đặt các công cụ sau:
- **Python 3** (dùng để chạy script xử lý chính)
- **Node.js** (hỗ trợ môi trường chạy agent)
- **ffmpeg** & **ffprobe** (xử lý định dạng và kiểm tra thời lượng tệp tin âm thanh)

### 1. Cài đặt trên macOS:
Bạn có thể tự động cài đặt tất cả các dependencies thông qua Homebrew bằng cách chạy script sau trong Terminal:
```bash
bash .agents/skills/sound-finder/scripts/setup_dependencies.sh
```
*Lưu ý: Nếu chưa cài đặt Homebrew, script sẽ tự động tìm và cài đặt Homebrew cho bạn.*

### 2. Cài đặt trên Windows:
Bạn có thể cài đặt nhanh các dependencies trên Windows bằng PowerShell (chạy dưới quyền Administrator) thông qua trình quản lý gói mặc định `winget`:

1.  **Cài đặt Python 3**:
    ```powershell
    winget install Python.Python.3
    ```
2.  **Cài đặt Node.js**:
    ```powershell
    winget install OpenJS.NodeJS
    ```
3.  **Cài đặt FFmpeg & FFprobe**:
    ```powershell
    winget install Gyan.FFmpeg
    ```
    *Lưu ý sau khi cài đặt winget:* Khởi động lại PowerShell hoặc Command Prompt để hệ thống cập nhật biến môi trường `PATH`. Để kiểm tra cài đặt thành công, chạy các lệnh:
    ```cmd
    python --version
    node -v
    ffmpeg -version
    ffprobe -version
    ```

---

## 🎵 Tính năng Quản lý Âm thanh (Sound Management)

Bộ công cụ cung cấp hai phương thức tìm kiếm và đồng bộ hóa âm thanh, tự động tối ưu hóa định dạng cho Unity:
*   **SFX (Hiệu ứng âm thanh)**: Tự động chuyển đổi sang định dạng `.wav` (PCM 16-bit).
*   **Music/BGM (Nhạc nền)**: Tự động chuyển đổi sang định dạng `.mp3` (Stereo, bitrate 192kbps).
*   **Đo thời lượng thực tế**: Sử dụng `ffprobe` để đo chính xác thời lượng tệp tin âm thanh tải về.
*   **Lưu trữ metadata**: Ghi nhận toàn bộ thông tin về giấy phép (license), tác giả, nguồn và thông số kỹ thuật vào [audio_manifest.json](file:///Users/admin/Projects/2026/asset-finding-skill/Assets/Audio/audio_manifest.json).

### 1. Tìm kiếm trực tiếp qua Chat (Skill: `sound-finder`)
*   **Áp dụng**: Khi người dùng yêu cầu trực tiếp trong chat (ví dụ: *"Tìm giúp mình tiếng nổ lớn trầm ấm"*).
*   **Quy trình**: Agent sẽ tìm kiếm trực tiếp trên các nguồn chia sẻ miễn phí hợp lệ (OpenGameArt, Freesound, Pixabay Audio, v.v.), sau đó chạy script `process_audio.py` để tải và import tài nguyên vào Unity.

### 2. Tìm kiếm hàng loạt qua file yêu cầu (Skill: `sound-finder-by-request`)
*   **Áp dụng**: Khi cần quản lý danh sách âm thanh lớn.
*   **Quy trình**: 
    1. Người dùng cập nhật các yêu cầu mới vào tệp [sound_requests.md](file:///Users/admin/Projects/2026/asset-finding-skill/sound_requests.md) với trạng thái là `Pending`.
    2. Yêu cầu Agent quét file. Agent sẽ tự động lọc, sắp xếp theo độ ưu tiên (`High` -> `Medium` -> `Low`), tìm kiếm tài nguyên phù hợp và thực hiện xử lý.
    3. Sau khi hoàn thành, Agent tự động cập nhật trạng thái trong file thành `Found` và chèn đường dẫn file cục bộ vào cột ghi chú.

### Hướng dẫn chạy Script xử lý âm thanh thủ công
Bạn có thể tự chạy script xử lý âm thanh trực tiếp từ Terminal:
```bash
python3 .agents/skills/sound-finder/scripts/process_audio.py \
  --url "LINK_DOWNLOAD_TRUCTIEP" \
  --type "sfx" \                  # Lựa chọn: sfx hoặc music
  --name "ten_file_khong_dau" \    # ID và tên file lưu trữ trong Unity (ví dụ: sfx_player_jump)
  --game "Ten_Game" \             # Tên game áp dụng
  --priority "High" \             # Độ ưu tiên (High / Medium / Low)
  --license "CC0" \               # Giấy phép (ví dụ: CC0, CC-BY 3.0)
  --author "Ten_Tac_Gia" \        # Tác giả hoặc Nguồn tài nguyên
  --description "Mo ta am thanh"
```

---

## 🎨 Tính năng Quản lý Reference (Hình ảnh & Video)

Để hỗ trợ việc thiết kế đồ họa và hiệu ứng (VFX) nhất quán, dự án cung cấp quy trình tìm kiếm và lưu trữ hình ảnh/video tham khảo có tổ chức. Dưới đây là hướng dẫn từng bước chi tiết (Step-by-Step) để thực hiện:

### Quy trình Từng Bước Tìm kiếm và Quản lý Reference

#### Bước 1: Tiếp nhận và Phân tích Yêu cầu
Khi nhận được yêu cầu từ Game Designer, Agent/Người dùng cần xác định rõ 4 thông tin đầu vào bắt buộc:
1.  **Mô tả chi tiết (Description)**: Chi tiết hiệu ứng, nhân vật hoặc UI cần tìm (Ví dụ: *"Hiệu ứng nổ lửa ma thuật kèm khói đen bay lên"*).
2.  **Thể loại game (Genre)**: Ví dụ: RPG, Casual, FPS, Platformer...
3.  **Phong cách Art (Art Style)**: Ví dụ: Stylized, Realistic, Pixel art, Chibi, Cartoon...
4.  **Định dạng mong muốn (Format)**: Image (Ảnh tĩnh, GIF, Sprite sheet), Video hoặc cả hai.

#### Bước 2: Phân loại Chuyên mục để Lựa chọn Kỹ năng
Dựa vào loại tài nguyên yêu cầu, chọn kỹ năng chuyên biệt tương ứng:
-   **Hiệu ứng VFX nói chung, Shader hoặc điều phối kết hợp**: Sử dụng kỹ năng `ref-effect-finding`.
-   **Sprite, Sprite sheet, hoạt ảnh 2D, nhân vật 2D**: Sử dụng kỹ năng `2d-ref`.
-   **Mô hình 3D, nhân vật 3D, môi trường 3D**: Sử dụng kỹ năng `3d-ref`.
-   **Giao diện người dùng (UI), bố cục HUD, các nút bấm, icons**: Sử dụng kỹ năng `ui-ref`.

#### Bước 3: Tìm kiếm Tài nguyên trên các Nguồn Ưu tiên
Thực hiện tìm kiếm trên internet bằng các từ khóa kết hợp từ Bước 1:
-   **Hình ảnh / Concept**: 
    -   *UI*: Tìm kiếm trên [GameUI Database](https://www.gameuidatabase.com), [Interface in Game](https://interfaceingame.com), Dribbble, Behance, Pinterest.
    -   *2D / 3D*: Tìm kiếm trên ArtStation, Pinterest, OpenGameArt.org, itch.io, Google Images.
-   **Video**: Tìm kiếm showreel hoặc gameplay walkthrough trên YouTube, TikTok.
    -   *Lưu ý bắt buộc đối với Video*: Khi chọn video làm mẫu, phải xác định chính xác thời điểm (phút, giây) xuất hiện hiệu ứng và **đính kèm timestamp** vào link (Ví dụ: `https://youtu.be/abc?t=45`).
-   **AI Generated Concept**: Chỉ sử dụng công cụ tạo ảnh AI (`generate_image`) khi yêu cầu quá đặc thù hoặc người dùng muốn thiết kế một concept độc quyền mới lạ.

#### Bước 4: Tải về và Chuẩn hóa Tệp tin Cục bộ
Tải hình ảnh (jpg, png, gif) hoặc video về thư mục dự án tương ứng:
-   Tài nguyên 2D: `Assets/References/2D/`
-   Tài nguyên 3D: `Assets/References/3D/`
-   Tài nguyên UI: `Assets/References/UI/`
*Quy chuẩn đặt tên tệp*: Viết thường, không dấu, phân tách bằng dấu gạch dưới `_` (Ví dụ: `hieu_ung_no_lua_2d.png`).

#### Bước 5: Cập nhật Manifest và Báo cáo Kết quả
1.  Mở tệp [ref_manifest.md](file:///Users/admin/Projects/2026/asset-finding-skill/ref_manifest.md) ở gốc thư mục dự án.
2.  Thêm một dòng mới vào bảng với định dạng:
    ```markdown
    | [Ngày yêu cầu] | [Chuyên mục (2D/3D/UI)] | [Art Style] | [Mô tả yêu cầu] | [Loại Ref (Image/Video)] | [Link kết quả trực tuyến] | [Đường dẫn cục bộ (Local Path)] | [Ghi chú chi tiết] |
    ```
    *(Nếu kết quả là AI Generated Concept, ghi rõ nguồn là `AI Generated Concept (Antigravity)` tại cột Link kết quả).*
3.  Báo cáo trực tiếp trong chat kèm link online và đường dẫn file cục bộ trong Unity để người dùng tiện kiểm tra.
