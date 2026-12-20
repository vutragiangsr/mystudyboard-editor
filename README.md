# StudyBoard Editor

Trình soạn ghi chú bài giảng: dán ảnh chụp màn hình (Ctrl+V), viết giải thích có công thức toán,
Gemini đặt tiêu đề và kiểm tra bạn hiểu bài chưa.

Repo này **chỉ chứa trình soạn**, không chứa ghi chú của ai. Ghi chú nằm trong thư mục trên máy bạn
(repo ghi chú riêng); API key Gemini chỉ lưu trong trình duyệt.

## Mở bằng link (không cần Terminal)

1. **Settings → Pages → Source: GitHub Actions**.
2. Tab **Actions** → workflow **Deploy editor to GitHub Pages** → **Run workflow**.
3. Mở `https://<tên-bạn>.github.io/studyboard-editor/` bằng Chrome hoặc Edge → bấm **Cài đặt app** ở cuối thanh địa chỉ.
4. Trong app: **📁 Mở thư mục dự án** → chọn **thư mục repo ghi chú** của bạn (thư mục có `src/`).

## Chạy offline

Bấm đúp `start.command` (Mac) hoặc `start.bat` (Windows). Cần Python 3.

## Phím tắt

| | |
|---|---|
| Ctrl+V ảnh ở bất kỳ đâu | Note mới có ảnh |
| Ctrl+Enter | Note chữ |
| `\` | Gợi ý ký hiệu toán |
| Ctrl+M | Khung công thức + bàn phím toán |
| Esc | Xong note |
| Ctrl+S | Lưu (tự lưu sau mỗi note và mỗi 20 giây) |
