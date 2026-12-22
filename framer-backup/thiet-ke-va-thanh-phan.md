# Thiết kế & thành phần dùng chung – MarketPulse.vn (Framer, bản chỉnh sửa mới nhất 22/12/2026, CHƯA publish)

Site Framer: https://marketpulsevn.framer.website · Project id fJ7J6CaVA98YO2skuLgp · Nền: remix mẫu AdScale
Thương hiệu: "Chứng Khoán Từ Số 0" / MarketPulse.vn · Mã giới thiệu SSI: 8D0824
Facebook: https://www.facebook.com/MarketPulse.Vn · Instagram: https://www.instagram.com/marketpulse.vn
Link mở tài khoản: https://iboard.ssi.com.vn/open-account?mgm=8D0824

## SEO mặc định (root)
- title: Chứng Khoán Từ Số 0 | Học chứng khoán cho người mới
- description: Học chứng khoán từ con số 0: lộ trình dễ hiểu, hướng dẫn mở tài khoản SSI trong 5 phút và cách đầu tư có trách nhiệm.

## Font
Inter Display (chính, thân và tiêu đề), Source Serif 4 (chữ nghiêng/serif cho điểm nhấn trong tiêu đề), Inter.

## Màu (Color Style)
| Tên | Giá trị |
| --- | --- |
| Black | rgb(26,26,26) |
| Grey | rgb(136,136,136) (chữ phụ thực tế hiển thị ~ rgb(109,109,109)) |
| White | #ffffff |
| Smoke | rgb(247,247,247) (nền trang) |
| Dark Smoke | rgb(241,241,241) |
| Dark Grey | rgb(48,48,48) |
| Purple | rgb(133,84,255) (màu nút nhấn) |
| Black 10% / 40% / 80% | rgba(26,26,26,0.1 / 0.4 / 0.8) |
| White 10% / 20% / 40% / 60% / 80% | rgba(255,255,255,…) |
Nút tím phụ: rgb(108,92,231) (nút hero "Hướng dẫn mở tài khoản SSI").

## Kiểu chữ (Text Style) – desktop / tablet / phone
| Kiểu | Font | Cỡ chữ (≥1200 / ≥810 / <810) | Line-height | Letter-spacing |
| --- | --- | --- | --- | --- |
| H1 | Inter Display 400 | 78 / 64 / 50 px | 72 / 58 / 46 | -5 / -4 / -3 |
| H1 (Italic) | Source Serif 4 400 | 78 / 64 / 50 | 72 / 58 / 46 | -5 / -4 / -3 |
| H1 (404) | Inter Display | 160 px, màu đen 10% | 100% | -5 |
| H2 | Inter Display | 64 / 58 / 46 | 68 / 62 / 50 | -3 / -3 / -2 |
| H2 (Italic) | Source Serif 4 | 64 / 58 / 46 | 68 / 62 / 50 | -4 / -4 / -3 |
| H3 | Inter Display | 48 / 42 / 36 | 52 / 46 / 40 | -2.5 / -2 / -1.5 |
| H3 (Italic) | Source Serif 4, màu đen 40% | 48 / 46 / 36 | 52 / 42 / 40 | -2.5 / -2 / -1.5 |
| H4 | Inter Display | 36 / 32 / 20 | 46 / 42 / 38 | -2 / -2 / -0.5 |
| H5 | Inter Display | 24 / 22 / 20 | 32 / 30 / 28 | -0.5 |
| Body 20 | Inter Display, xám | 20 | 32 | -0.5 |
| Body 18 | Inter Display, xám | 18 | 30 | -0.5 |
| Body 16 | Inter Display, đen 80% | 16 | 27 | -0.5 |
| Body 14 | Inter Display, xám | 14 | 21 | -0.5 |
| Button 16 | Inter Display 500, trắng | 16 | 24 | -0.5 |
| Button 14 | Inter Display 500, trắng | 14 | 21 | -0.5 |
Kiểu riêng cho bài viết Kho kiến thức (đã thu nhỏ để không bị "to kiểu AI"):
| Article H2 | 30 / 28 / 23 px | lh 38 / 36 / 31 | ls -0.8 / -0.7 / -0.5 |
| Article H3 | 24 / 22 / 20 | 32 / 30 / 28 | -0.6 / -0.5 / -0.4 |
| Article H4 | 20 / 19 / 18 | 28 / 27 / 26 | -0.4 / -0.3 / -0.3 |
| Article Body | 17 / 17 / 16, xám | 29 / 29 / 26 | -0.3 / -0.3 / -0.2, khoảng cách đoạn 26 / 24 / 22 |
| Article Table Cell | 15 / 15 / 13 | 22 / 22 / 19 | 0 |
Quy tắc: nội dung được căn đều hai bên (justify). Bảng trong bài có viền lưới đầy đủ.

## Breakpoint
Desktop 1200 px · Tablet 810 px · Phone 390 px (trang Lộ trình, Mở tài khoản, Về chúng tôi đặt tên "Breakpoint 2/3" nhưng cùng độ rộng).

## Thanh điều hướng (Nav Bar, dùng chung qua layout template "Main")
- Logo -> /
- Menu: Trang chủ (/) · Lộ trình (/lo-trinh) · Mở tài khoản (/mo-tai-khoan) · Kho kiến thức (/case-studies) · Về chúng tôi (/ve-chung-toi)
- Nút phải: "Xem lộ trình" (/lo-trinh) và nút đen "Mở tài khoản" (/mo-tai-khoan)
- Phone: nút 3 gạch đen (hamburger), bấm mở menu thả xuống (Trang chủ, Lộ trình, Mở tài khoản, …) và đổi thành dấu ✕ để đóng; nút "Mở tài khoản" ở thanh trên được ẩn.

## Chân trang (Footer)
- Tên: Chứng Khoán Từ Số 0 · logo FB và IG (SVG) -> trang FB/IG ở trên
- Dòng bản quyền: "© 2026 Chứng Khoán Từ Số 0. Nội dung mang tính giáo dục, không phải lời khuyên đầu tư." (bản desktop ghi "© 2026 MarketPulse.vn - …")
- Liên kết: CHÍNH SÁCH BẢO MẬT (/privacy-policy) · CÂU HỎI THƯỜNG GẶP (/cau-hoi-thuong-gap) · ĐIỀU KHOẢN (/terms-conditions)
- Còn sót chữ mẫu tiếng Anh ẩn/hiện: "Subscribe to our Newsletter / Get productivity tips & insights straight to your inbox." (nên bỏ khi dựng lại)
- Phone: các cột menu và link xếp dọc, tự xuống dòng (không bị tràn / chồng chữ).

## Khối "Theo dõi mỗi ngày để tự học!" (component Follow Social Section, có ở mọi trang)
- Tiêu đề: Theo dõi mỗi ngày để / tự học!
- Mô tả: Kiến thức nằm trên website. Hằng ngày, hãy theo dõi Facebook và Instagram MarketPulse.Vn để tự học đều đặn và không bỏ lỡ nội dung mới.
- Nút: "Theo dõi Facebook" (nút trắng/đen) · "Theo dõi Instagram" (nút tím rgb(133,84,255)) + hai nút logo tròn FB, IG
- Có 3 biến thể Desktop / Tablet / Phone (phone: chữ 30 px, "tự học!" 32 px, mô tả 16/26, căn giữa).

## Component dùng lại
Button · Nav Bar · Footer · Nav Menu · Chip · Helper/Clients Logo · Feature Card · Feature Mini Card · Testimonial Card · Check Points (dấu ✔ + 1 dòng chữ) · Pricing Container (2 thẻ trắng và đen bằng chiều cao, gồm "Ba thứ cần có…") · Overview Card · Accordion + FAQs (15 câu trên trang chủ) · Social Icon · Metrics Section · Sections/FAQ · Blog Card · Form Button · Process Card · Follow Social Section.

## FAQ trang chủ (component Accordion, còn 15 câu sau lần dọn cuối)
Câu giữ lại cuối cùng (về theo dõi tin mỗi ngày) kết thúc bằng: "Hãy follow kênh MarketPulse.Vn trên Facebook và Instagram ngay hôm nay để theo dõi tin mỗi ngày." Lưu ý: nội dung 15 câu nằm trong component nên chưa xuất từng câu; nội dung đầy đủ nhất của hỏi đáp có ở file 12-cau-hoi-thuong-gap.md.

## Việc còn dang dở (tại thời điểm sao lưu)
1. Bảng 4 cột trở lên trong bài (Chứng khoán là gì?, ETF là gì…, Cách quản lý danh mục…) có thể bị tràn trên điện thoại, chưa chốt cách xử lý (cuộn ngang hay chuyển thành thẻ).
2. Bài viết mở đầu tại vị trí cuối trang (scroll-to-top) mới sửa, chưa kiểm tra trên bản live.
3. Chip "Last Updated on … 2025" trên trang Điều khoản, Chính sách bảo mật và FAQ là nhãn mẫu cũ, cần sửa thành 24/11/2026 hoặc bỏ.
4. Các thay đổi sau lần publish gần nhất (nút 3 gạch, chân trang, khối theo dõi trên điện thoại, dọn trang Mở tài khoản, xóa 5 câu FAQ) CHƯA publish trên Framer.
