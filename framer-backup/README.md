# Sao lưu website MarketPulse.vn (Framer) – 22/12/2026

Bản sao lưu **nội dung chữ + cấu trúc** của website https://marketpulsevn.framer.website tại thời điểm 22/12/2026,
lấy từ **bản chỉnh sửa mới nhất trong Framer** (có các sửa đổi CHƯA publish: nút 3 gạch trên điện thoại, chân trang, khối "Theo dõi mỗi ngày để tự học", dọn trang Mở tài khoản, xóa 5 câu FAQ trang chủ).

## Cấu trúc
- `thiet-ke-va-thanh-phan.md` – font, màu, kiểu chữ, breakpoint, thanh menu, chân trang, các component dùng chung, việc còn dang dở.
- `pages/` – 12 trang (trang chủ, 404, điều khoản, bảo mật, liên hệ, danh sách Kho kiến thức, mẫu chi tiết bài, lộ trình, mở tài khoản, về chúng tôi, hỗ trợ 1-1, FAQ), mỗi trang đủ các breakpoint Desktop / Tablet / Phone (nội dung giống nhau, khác bố cục).
- `kho-kien-thuc/` – 16 bài của CMS "Case Studies" (đổi tên thành Kho kiến thức), mỗi bài một file Markdown có phần đầu (front-matter) gồm title, slug, date, pillar, duration, mô tả, ảnh.

## Chưa có trong bản sao lưu này
- **Ảnh**: chỉ ghi mã ảnh Framer (`image_asset`, ảnh trang). Framer không cho tải ảnh gốc ra từ đây; cần lấy lại từ Framer (Assets) hoặc từ ảnh live khi dựng Netlify. Logo FB/IG vẽ bằng SVG.
- **Mã nguồn Framer**: Framer không xuất được mã HTML/CSS; trang mới trên Netlify sẽ được dựng lại từ nội dung và thiết kế ở đây.
