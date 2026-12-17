# QUY TRÌNH VẬN HÀNH MARKETPULSE (OPS) – Sally chốt 21/11/2026

Đọc cùng RULES.md (thiết kế, nội dung). File này nói **làm thế nào và khi nào**.

## 0. Nguyên tắc lưu trữ và Buffer
- Bài được chuẩn bị TRƯỚC và lưu trong repo này (thư mục theo ngày). Repo là kho bài; Sally xem trước ở đây.
- **Buffer chỉ nhận bài đúng lúc đăng** (mode=shareNow). KHÔNG hẹn giờ trước trên Buffer, không để bài chờ (gói Free, giới hạn 10 bài chờ). Story: đợi 5 phút sau bài feed rồi shareNow.
- Ngoại lệ duy nhất: không có.
- Mỗi bài chỉ đăng 1 lần trên mỗi kênh. Lỗi (kể cả Instagram "flagged as potential spam", "unknown error") thì KHÔNG đăng lại, báo Sally.

## 1. Cấu trúc thư mục một bài ("bài sẵn sàng")
`<YYYY-MM-DD>/<slot>/` với slot ∈ sang, ptcp, chieu (ảnh nằm ngay `<YYYY-MM-DD>/` cho bài chiều), toi, nen, pa. Bài sẵn sàng khi có đủ:
- ảnh slide (`mp_*.png`), `story.jpg`, `caption_ig.txt`, `caption_fb.txt`, file dữ liệu (`data.json` / `data_phien.json`) và `story.json`.
- Chuyện F0: ảnh trong `chuyen-f0/tap<N>/` (tap<N>_1..6.png, story.jpg), caption và altText trong `chuyen-f0/queue.json`.

## 2. Thiết lập chung (mọi phiên)
1. add_repo owner=sallytovy-sys repo=marketpulse-assets access=push; `git clone --depth 1 https://github.com/sallytovy-sys/marketpulse-assets /home/claude/marketpulse-assets` (timeout dài). Đọc RULES.md và OPS.md.
2. Font (khi cần dựng ảnh): `mkdir -p ~/.fonts && cd ~/.fonts && curl -sSLf -o InterTight.ttf "https://raw.githubusercontent.com/google/fonts/main/ofl/intertight/InterTight%5Bwght%5D.ttf" && curl -sSLf -o BeVietnamPro-Bold.ttf "https://raw.githubusercontent.com/google/fonts/main/ofl/bevietnampro/BeVietnamPro-Bold.ttf" && fc-cache -f`.
3. Push: commit (kết thúc message bằng "Co-Authored-By: Claude <noreply@anthropic.com>"), `git -c push.negotiate=true push origin main`; bị từ chối thì `git fetch --depth=50 origin main:refs/remotes/origin/main && git rebase origin/main` rồi push lại.
4. Buffer: organizationId 654ca3e8e1ed273c76333fd9; Instagram channelId 6afd869dece6dfde5f0963f4 (marketpulse.vn), Facebook channelId 6afd8e12ece6dfde5f09b740 (MarketPulse.Vn). Kiểm tra lại bằng list_channels nếu lỗi.

## 3. THỦ TỤC ĐĂNG (dùng cho mọi slot)
1. Kiểm tra trùng: list_posts hôm nay, tìm bài có tiêu đề slot (VD "DOANH NGHIỆP SÁNG NAY", "CHUYỆN F0 · TẬP N", "THỊ TRƯỜNG PHIÊN", "TIN NÓNG TỐI NAY", "HỌC NẾN NHẬT", "PRICE ACTION"). Đã có trên kênh nào thì không đăng lại kênh đó.
2. Kiểm tra mọi link ảnh `https://raw.githubusercontent.com/sallytovy-sys/marketpulse-assets/main/<đường dẫn>` trả HTTP 200 (404 thì chờ 3 phút, thử tối đa 3 lần; vẫn lỗi thì báo, không đăng).
3. Bài feed, cả 2 kênh: create_post mode=shareNow, schedulingType=automatic, ảnh theo thứ tự (url + altText), text = caption_ig.txt (Instagram) / caption_fb.txt (Facebook) NGUYÊN VĂN. Instagram metadata {"instagram":{"type":"post","shouldShareToFeed":true}}; Facebook {"facebook":{"type":"post"}}. Sau ~30 giây get_post xác nhận "sent".
4. `sleep 300` (5 phút), rồi story ở các kênh có bài feed "sent": create_post mode=shareNow, không text, ảnh story.jpg; Instagram {"instagram":{"type":"story","shouldShareToFeed":false}}; Facebook {"facebook":{"type":"story"}}. get_post xác nhận.
5. Bài lỗi ở kênh nào: không đăng lại, không đăng story kênh đó, báo Sally.

## 4. Lịch
| Giờ | Ngày | Việc | Slot |
|---|---|---|---|
| 7:43 | T2–T6 | ~~ĐĂNG bài sáng "Doanh nghiệp sáng nay"~~ TẠM HOÃN từ 08/12/2026 | sang |
| 7:58 | T2/T4/T6 | ĐĂNG bài Price Action sáng đã chuẩn bị (§5.7) | pa |
| 8:43 | T7–CN | ĐĂNG bài nến (thiếu thì dựng gấp §5.4) | nen |
| 11:43 | Hằng ngày | ĐĂNG Chuyện F0 theo queue.json | F0 |
| 16:05 | T2–T6 | DỰNG + ĐĂNG bài phiên (dữ liệu chỉ có sau giờ đóng cửa) | chieu |
| 17:47 | Hằng ngày | CHUẨN BỊ tin tối hôm nay (§5.3), không đụng Buffer | toi |
| 18:58 | Hằng ngày | ĐĂNG tin tối đã chuẩn bị | toi |
| 20:43 | CN–T5 | ~~CHUẨN BỊ bài sáng (§5.1)~~ TẠM HOÃN từ 08/12/2026 | sang |
| 20:33 | CN/T3/T5 | CHUẨN BỊ Price Action sáng hôm sau (§5.7), không đụng Buffer | pa |
| 20:23 | T2–T6 | SÀNG LỌC + CHUẨN BỊ phân tích cổ phiếu (§5.6), không đụng Buffer | ptcp |
| 20:58 | T2–T6 | ĐĂNG phân tích cổ phiếu nếu đã chuẩn bị (lúc 21:00) | ptcp |
| 19:13 | T2/T4/T6 | CHUẨN BỊ Tin nóng phân tích 1 mã (§5.8), không đụng Buffer | toi |
| 20:58 | T2/T4/T6 | ĐĂNG Tin nóng phân tích 1 mã đã chuẩn bị (lúc 21:00) | toi |
| 20:13 | T6 | CHUẨN BỊ 4 bài kỹ thuật T7 + CN (§5.4), không đụng Buffer | nen, pa |
Mỗi lần CHUẨN BỊ xong: báo Sally (tiêu đề, nội dung chính, đường dẫn thư mục) để Sally xem trước; Sally muốn sửa thì sửa trong repo trước giờ đăng.

## 5. Cách dựng từng loại bài
### 5.1 Bài sáng "💼 DOANH NGHIỆP SÁNG NAY" (XANH DƯƠNG, `tools/render.py --kind sang`)
- Chủ đề theo thứ của NGÀY ĐĂNG: T2 lịch sự kiện tuần (marketdata_list_corporate_actions, 3–5 DN); T3 soi lợi nhuận quý gần nhất (fundamental_list_income_summary); T4 định giá (fundamental_list_financial_ratios, fundamental_list_valuation_history); T5 sức khỏe tài chính (balance sheet, cash flow, ratios); T6 so sánh cùng ngành (research_list_ssi100_stocks + ratios).
- 1 mã VN30/SSI100, ưu tiên mã nóng phiên gần nhất (top_stocks, daily_stock_infor) hoặc vừa ra BCTC; không lặp mã đã làm trong 10 ngày (xem */sang/data.json).
- Đọc số: length_report 1–4 quý, 5 cả năm, 6/9 lũy kế; ROE/biên là phân số, quý là TTM; tự tính lại mọi %. Điểm SSI Research là thứ hạng tương đối, ghi "không phải khuyến nghị". Không giá mục tiêu, không "nên mua", không suy đoán nguyên nhân dữ liệu không nêu.
- data.json theo tools/examples/morning_FPT.json (4 slide, "kind":"sang", source BCTC quý). Chạy `python3 tools/render.py <data.json> <YYYY-MM-DD>/sang --kind sang`; xóa *.html; mở ảnh 1 kiểm tra màu xanh dương, không tràn.
- story.json theo tools/examples/story_sang_FPT.json → `python3 tools/story.py <story.json> <YYYY-MM-DD>/sang/story.jpg --kind sang`.
- Caption (lưu caption_ig.txt / caption_fb.txt): "💼 DOANH NGHIỆP SÁNG NAY: <MÃ>" (FB thêm " – <TIÊU ĐỀ IN HOA>") · hook · 📊 3 gạch số liệu · 🔎 Điểm đáng chú ý · 📉/📈 định giá/chỉ số · ⭐ điểm SSI Research · 👉 "Vuốt để xem chi tiết 4 biểu đồ." (FB "Xem chi tiết trong 4 hình.") · 💬 câu hỏi · 🔔 Theo dõi @marketpulse.vn (FB MarketPulse.Vn) · 📊 Nguồn: SSI · BCTC quý X/2026 | Nội dung chỉ mang tính thông tin, không phải khuyến nghị đầu tư. · #<MÃ> #chungkhoan #baocaotaichinh #phantichcoban #dautu #marketpulse.
- Chuẩn bị tối hôm trước dùng dữ liệu phiên vừa đóng cửa; ghi rõ "phiên DD/MM" khi nhắc giá.

### 5.2 Bài chiều "📉📈 THỊ TRƯỜNG PHIÊN" (CAM, `tools/render.py --kind chieu`)
- Dữ liệu SSI hôm nay: VNINDEX, VN30 (index_daily_data, includeToday); không có dòng hôm nay thì chờ 20 phút, thử tối đa 2 lần, vẫn không có thì DỪNG, báo "Không có dữ liệu phiên hôm nay". Đếm chuỗi phiên tăng/giảm liên tiếp từng phiên trước khi viết "N phiên liên tiếp".
- top_stocks (HOSE, topbytradingamount, range=1d, toDate=hôm nay, limit=24); daily_stock_infor tuần tự 8–10 mã lớn (net_buy_sell_value = khối ngoại ròng).
- data_phien.json theo tools/examples/afternoon_1811.json (4 slide: tổng quan + trụ; 5 mã tăng mạnh; 5 mã giảm mạnh; khối ngoại "tính trên các mã lớn marketpulse theo dõi"). `python3 tools/render.py <data_phien.json> <YYYY-MM-DD> --kind chieu`; kiểm tra màu cam.
- story.json theo tools/examples/story_chieu_1911.json → `tools/story.py ... <YYYY-MM-DD>/story.jpg --kind chieu`.
- Caption: "📉/📈 THỊ TRƯỜNG PHIÊN DD/MM: <TIÊU ĐỀ IN HOA>" · đoạn chỉ số · đoạn độ rộng/trụ · đoạn khối ngoại · 👉 Vuốt để xem đầy đủ… (FB "Xem đầy đủ trong 4 hình: …") · 💬 · 🔔 · 📊 Nguồn: SSI | … · #chungkhoan #vnindex #thitruongchungkhoan #khoingoai #dautu #marketpulse. Lưu caption_ig.txt/caption_fb.txt trong `<YYYY-MM-DD>/`, rồi ĐĂNG ngay (§3).

### 5.3 Tin tối "🔥 TIN NÓNG TỐI NAY" (ĐỎ trên nền tối, `tools/render_toi.py`)
- Tìm tin 24–48 giờ (WebSearch/WebFetch các báo tài chính chính thống + SSI company_news): mã/DN được nhắc nhiều nhất; câu chuyện DN/lãnh đạo; giao dịch nội bộ/cổ đông lớn ĐÃ ĐĂNG KÝ còn trong thời gian thực hiện; sự kiện ảnh hưởng giá. Mở bài gốc xác minh từng số, tên, chức vụ, thời gian. Vụ án/tranh chấp chỉ nêu đúng như cơ quan chức năng/DN công bố ("theo …"). Không tin đồn, không suy đoán, không khuyến nghị. Không lặp câu chuyện chính của 3 ngày gần nhất trừ khi có diễn biến mới.
- `<YYYY-MM-DD>/toi/data.json` theo tools/examples/toi_2111.json (cover / timeline / table / deals [/ deals]). `python3 tools/render_toi.py <data.json> <YYYY-MM-DD>/toi`; overflow True thì rút gọn. story.json theo tools/examples/story_toi_2111.json → `tools/story.py ... --kind toi`.
- Caption theo mẫu 2026-11-21/toi/caption_ig.txt và caption_fb.txt.
- Không chắc thông tin → không dùng tin đó; không đủ tin chắc chắn → báo Sally, không đăng.

### 5.4 Kỹ thuật cuối tuần (XANH NGỌC, `tools/render_ta.py`)
- Bài tiếp theo trong tools/ta_curriculum.json (nen / pa) chưa có trong done; thêm "<YYYY-MM-DD>: <tên>" vào done khi chuẩn bị xong.
- Ví dụ THẬT từ SSI (VNINDEX/VN30 hoặc mã VN30, 3–6 tháng), kiểm tra điều kiện bằng script Python trên OHLC; nêu diễn biến sau đó kể cả khi tín hiệu thất bại.
- data.json theo tools/examples/nen_2211.json hoặc pa_2111.json (5 slide). `python3 tools/render_ta.py <data.json> <YYYY-MM-DD>/<nen|pa>`. story.json theo tools/examples/story_ta_pa.json ("series" nen/pa) → `tools/story.py ... --kind ta`.
- Caption theo mẫu 2026-11-22/nen/caption_*.txt và 2026-11-21/pa/caption_*.txt.

### 5.5 Chuyện F0
- Chỉ đăng tập trong chuyen-f0/queue.json có date = hôm nay, status = pending; caption ig/fb và alt lấy nguyên văn; story là chuyen-f0/tap<N>/story.jpg (thiếu thì `tools/story.py chuyen-f0/tap<N>/tap<N>_1.png chuyen-f0/tap<N>/story.jpg --kind f0`). Đăng xong đổi status = posted, push.
- TỰ SOẠN TẬP MỚI (Sally cho phép 17/12/2026, không cần duyệt): sau khi đăng xong, nếu số tập pending cho các ngày SAU hôm nay ≤ 2 thì soạn thêm 7 tập, xếp vào các ngày còn trống kế tiếp, status = pending, báo Sally danh sách tiêu đề. Hôm nay không có tập nào thì soạn 7 tập trước, tập đầu xếp vào hôm nay rồi đăng.
  1. Ý tưởng: 1 sai lầm/hiểu lầm thật của người mới, 1 bài học rõ; không trùng chủ đề với bất kỳ tập nào trong queue.json. Nhân vật và công ty hư cấu, không nêu mã thật hay doanh nghiệp thật.
  2. Kiến thức phải đúng; điều gì phụ thuộc quy định hiện hành (thuế, phí, T+, loại lệnh, biên độ…) thì tra nguồn chính thức, không chắc thì không dùng. Mọi phép tính kiểm tra lại bằng code. Không khuyến nghị mua/bán, không giá mục tiêu.
  3. Ảnh: thêm file mới theo mẫu `chuyen-f0/eps4.py` (6 slide: bìa · 2–4 diễn biến · 5 bài học + chú nến · 6 checklist), thiết kế giữ nguyên. Chuẩn bị: `mkdir -p /home/claude/post /home/claude/story && cp chuyen-f0/mascot.py /home/claude/post/ && cp tools/icon.png /home/claude/story/`; font BeVietnamPro-Medium, BeVietnamPro-Bold, Anton-Regular (google/fonts ofl/bevietnampro, ofl/anton) vào /root/.fonts. Story: `tools/story.py ... --kind f0`.
  4. Caption + alt: file mới theo mẫu `chuyen-f0/captions4.py`; ig ≤ 2.100 ký tự (đếm UTF-16).
  5. Mở xem đủ 6 slide của từng tập: chữ không tràn, không đè, số trên ảnh khớp caption. Tập nào không đạt thì sửa; vẫn không đạt thì không đưa vào hàng chờ.
  6. Commit + push, kiểm tra link ảnh trả 200.

### 5.6 Phân tích cổ phiếu "🔍 PHÂN TÍCH CỔ PHIẾU" (XANH DƯƠNG, `tools/ptcp/`)
- Tần suất: tối đa 3 bài/tuần (T2–T6), mục tiêu 2. Đếm bài tuần này bằng thư mục `*/ptcp/` có từ thứ Hai. Đã đủ 3 thì bỏ qua. Không lặp lại cùng mã trong 4 tuần.
- Sàng lọc sau phiên (HOSE, cả tăng và giảm): marketdata_list_top_stocks topIncreaseByPercent / topDecreaseByPercent range 1d và 1w; chỉ xét mã có thanh khoản bình quân ≥ 20 tỷ đồng/phiên. Đạt chuẩn khi: biến động ≥ 15% trong ≤ 5 phiên, HOẶC khối lượng phiên ≥ 5 lần trung bình 20 phiên kèm biến động ≥ 5%. Không mã nào đạt thì KHÔNG làm (trừ thứ Năm/thứ Sáu khi tuần mới có 0–1 bài: chọn mã nổi bật nhất có thanh khoản ≥ 20 tỷ).
- Dữ liệu: marketdata_list_stock_daily_data (3 tháng), marketdata_list_company_news (1 tháng, để giải thích nguyên nhân; không có tin thì nói thẳng), fundamental_list_income_summary (7 quý), fundamental_list_financial_ratios (EPS, BVPS, ROE/ROA TTM). P/E, P/B tính lại theo giá đóng cửa mới nhất.
- Dựng: sửa `tools/ptcp/data.py` (OHLCV), các vùng/nhãn trong `charts.py`, chữ trong `slides.py`; story.jpg = slide 1 trên nền #0F1A33 1080×1920 kèm "PHÂN TÍCH CỔ PHIẾU MỚI". Mở ảnh kiểm tra chữ chồng chữ trước khi lưu.
- Caption: "🔍 PHÂN TÍCH CỔ PHIẾU | <MÃ> <±x%> <TIÊU ĐỀ IN HOA>" · 4 đoạn ①–④ · "👉 3 điều cần theo dõi" · câu hỏi · Nguồn SSI · "⚠️ Bài viết chỉ nhằm mục đích thông tin, không phải khuyến nghị đầu tư." · #MarketPulse #<MÃ> #PhanTichCoPhieu #ChungKhoan. Lưu `<YYYY-MM-DD>/ptcp/`.
- Kiểm tra số liệu trước khi lưu: mọi % tính lại bằng code, không nói "trần" nếu giá đóng cửa chưa bằng giá trần.

### 5.7 Price Action sáng T2/T4/T6 (XANH NGỌC, `tools/render_ta.py` series "pa") – Sally duyệt mẫu FPT 08/12/2026
- Đăng 8h00 T2/T4/T6; chuẩn bị tối hôm trước (CN/T3/T5). Thư mục `<ngày đăng YYYY-MM-DD>/pa/`. Đã là bài sẵn sàng (§1) thì không làm lại.
- Chọn 1 mã VN30 (hoặc VNINDEX/VN30) có cấu trúc giá rõ ràng ở phiên vừa đóng cửa (vừa chạm/vượt/thủng vùng hỗ trợ–kháng cự quan trọng, đáy/đỉnh cao hơn hoặc thấp hơn, nến có khối lượng lớn). Không lặp mã đã làm trong 10 ngày (xem */pa/data.json). Dữ liệu SSI marketdata_list_stock_daily_data khoảng 2–3 tháng; MỌI mốc giá, % và tỷ lệ khối lượng tính bằng script Python trên OHLCV.
- data.json theo tools/examples/pa_sang_mau.json: "series":"pa" (nhãn "📐 PRICE ACTION", không ghi "chuyên sâu"), "tag":"DDMM", "kicker":"<Thứ> · DD/MM/YYYY · Price Action", "source":"Nguồn: SSI · giá <MÃ> theo ngày". 7 slide:
  1 cover: "<MÃ>: <điểm chính>" + sub 1–2 câu;
  2 chart "Bước 1 · Xác định xu hướng": toàn giai đoạn, hl đỉnh/đáy then chốt, marks giá;
  3 chart "Bước 2 · Vùng hỗ trợ": ~15 phiên gần nhất, zone hỗ trợ, marks các lần chạm;
  4 chart "Bước 3 · Vùng kháng cự": ~20 phiên gần nhất, zone kháng cự, hl phiên gần nhất, marks là ngày (DD/MM);
  5 list "Bước 4 · Đọc cây nến <DD/MM>": OHLC, râu/thân, khối lượng so với TB 20 phiên, ý nghĩa;
  6 list "Bước 5 · Kịch bản theo dõi": 3–4 mốc "Nếu đóng cửa trên/dưới X: …" (chỉ mô tả cấu trúc, không dự báo, không khuyên mua/bán);
  7 list "Bài học price action": 4 nguyên tắc.
- `python3 tools/render_ta.py <data.json> <ngày>/pa`; overflow True thì rút gọn. Mở slide 1, 2, 4 kiểm tra chữ không tràn, nhãn không đè nhau.
- story.json theo tools/examples/story_ta_pa.json ("series":"pa") → `python3 tools/story.py <story.json> <ngày>/pa/story.jpg --kind ta`.
- Caption (caption_ig.txt dài, caption_fb.txt) theo mẫu 2026-12-09/pa/: dòng đầu "📐 PRICE ACTION · <MÃ>: <TIÊU ĐỀ>", tóm tắt 5 bước, câu hỏi kéo bình luận, "🔔 Theo dõi @marketpulse.vn" (FB "MarketPulse.Vn"), "📊 Nguồn: SSI | Kiến thức tham khảo, không phải khuyến nghị đầu tư.", #<MÃ> #priceaction #phantichkythuat #chungkhoan #marketpulse.
- Không dòng công khai hoa hồng, không link UTM dài, không khuyến nghị mua/bán, không giá mục tiêu, không dự báo giá bằng con số.

### 5.8 Tin nóng phân tích 1 mã T2/T4/T6 (ĐỎ nền tối, `tools/render_toi.py`) – Sally duyệt mẫu TLG 08/12/2026
- Đăng 21h00 T2/T4/T6 (feed + story); chuẩn bị 19h13 cùng ngày. Thư mục `<hôm nay YYYY-MM-DD>/toi/`. Đã là bài sẵn sàng thì không làm lại. (Story Tin nóng tối T3/T5 là lịch khác.)
- Chọn 1 mã có tin quan trọng nhất trong 24–48 giờ (M&A/chào mua, giao dịch lớn của nội bộ/cổ đông lớn, KQKD bất ngờ, sự kiện ảnh hưởng giá…), ưu tiên mã được báo tài chính nhắc nhiều nhất; không lặp mã chính của 7 ngày gần nhất (*/toi/data.json, story.json) trừ khi có diễn biến mới. Lưu nguồn đã xác minh vào `toi/nguon.md`.
- Dữ liệu SSI: marketdata_list_stock_daily_data (3 tháng), fundamental_list_income_summary, fundamental_list_financial_ratios. Mọi %, P/E, P/B, tỷ lệ khối lượng tự tính bằng code (P/E, P/B theo giá đóng cửa mới nhất và EPS/BVPS quý gần nhất của SSI).
- data.json theo tools/examples/toi_1ma_mau.json (cấu trúc toi_2111.json), "source":"Nguồn: <các nguồn chính>, dữ liệu SSI". 6 slide `python3 tools/render_toi.py <data.json> <hôm nay>/toi`:
  1 cover: kicker "<Thứ> · DD/MM/YYYY", headline "<MÃ>: <tin chính>", 3 bullets (tin, phản ứng giá, khối lượng so với TB 20 phiên);
  2 timeline "Diễn biến": 3–4 mốc đã xác minh (bối cảnh giá trước tin → công bố → phản ứng giá từng phiên);
  3 table "Thương vụ / Sự kiện": 3 dòng số liệu chính + note ghi nguồn;
  4 table "Kết quả kinh doanh": LN cổ đông công ty mẹ quý gần nhất và lũy kế, doanh thu, so cùng kỳ; note ghi kỳ báo cáo, đã/chưa kiểm toán;
  5 table "Định giá": P/E, P/B (giá hiện tại và, nếu có, giá thương vụ), ROE 12 tháng; note "Không phải định giá hay giá mục tiêu";
  6 cover kicker "MarketPulse theo dõi tiếp", headline "3 điều cần chú ý", 3 bullets.
  overflow True thì rút gọn. Mở slide 1, 3, 5 kiểm tra chữ không tràn.
- story.json theo tools/examples/story_toi_2111.json → `python3 tools/story.py <story.json> <hôm nay>/toi/story.jpg --kind toi`.
- caption_ig.txt (DÀI) và caption_fb.txt theo mẫu 2026-11-21/toi/caption_*.txt, dòng đầu "🔥 TIN NÓNG TỐI NAY · <MÃ>: <TIÊU ĐỀ>", ghi nguồn, "Không phải khuyến nghị đầu tư". Không dòng công khai hoa hồng, không link UTM dài, không khuyến nghị mua/bán, không giá mục tiêu.
- Không đủ thông tin chắc chắn cho bất kỳ mã nào → KHÔNG tạo bài, báo Sally lý do.
- Commit + push; kiểm tra raw.githubusercontent.com của ảnh 1 trả 200.
