import base64,asyncio
from playwright.async_api import async_playwright
def img(p): return 'data:image/png;base64,'+base64.b64encode(open(p,'rb').read()).decode()
CSS="""*{margin:0;box-sizing:border-box}body{width:1080px;height:1350px;font-family:'Be Vietnam Pro';background:#fff;color:#1F2328;position:relative;overflow:hidden}
.top{height:14px;background:#1D5FD1}.hd{display:flex;justify-content:space-between;padding:34px 64px 0;font:700 24px 'Be Vietnam Pro';color:#1D5FD1;letter-spacing:1px}
.hd span:last-child{color:#6B7280;font-weight:600}.wrap{padding:30px 64px}
h1{font:800 64px/1.12 'Be Vietnam Pro';letter-spacing:-1px;margin-bottom:22px}h2{font:800 50px/1.15 'Be Vietnam Pro';margin-bottom:18px}
.k{display:inline-block;background:#E8EFFC;color:#1D5FD1;font:700 24px 'Be Vietnam Pro';padding:8px 18px;border-radius:30px;margin-bottom:22px}
p,li{font-size:30px;line-height:1.45}.chart{width:100%;border-radius:18px;border:2px solid #EEF0F3;margin:10px 0 18px}
.ft{position:absolute;bottom:0;left:0;right:0;padding:22px 64px;border-top:2px solid #EEF0F3;display:flex;justify-content:space-between;font-size:20px;color:#6B7280}
.grid{display:grid;grid-template-columns:1fr 1fr;gap:20px;margin:18px 0}.card{background:#F5F7FA;border-radius:18px;padding:22px 26px}
.card b{display:block;font:800 46px 'Be Vietnam Pro';color:#1D5FD1}.card span{font-size:23px;color:#4B5563}
ul{padding-left:0;list-style:none}li{margin:14px 0;padding-left:46px;position:relative}li i{position:absolute;left:0;font-style:normal}
.dark{background:#0F1A33;color:#fff}.dark .hd span:last-child{color:#9AA4B8}.dark .ft{border-color:#24304d;color:#9AA4B8}
.big{font:800 150px/1 'Be Vietnam Pro';color:#4ADE80;letter-spacing:-4px}
"""
FT='<div class="ft"><span>Nguồn: SSI · Dữ liệu đến 17/12/2026</span><span>Không phải khuyến nghị đầu tư</span></div>'
def page(body,n,dark=False):
    return f'<html><head><style>{CSS}</style></head><body class="{"dark" if dark else ""}"><div class="top"></div><div class="hd"><span>🔍 PHÂN TÍCH CỔ PHIẾU</span><span>MarketPulse.Vn · {n}/6</span></div>{body}{FT}</body></html>'
S=[]
S.append(page("""<div class="wrap" style="padding-top:110px"><div class="k" style="background:#1D5FD1;color:#fff">PNJ · Vàng bạc Đá quý Phú Nhuận</div>
<div class="big">+32,1%</div><p style="font-size:34px;color:#9AA4B8;margin:10px 0 50px">sau 5 phiên (10/12 → 17/12)</p>
<h1>4 phiên trần liên tiếp,<br>rồi chững lại ở 14.800.<br>Vượt được vùng cản?</h1>
<p style="color:#C9D1E0;margin-top:30px">Đọc 4 lớp dữ liệu: giá · khối lượng · lợi nhuận · định giá 👉</p></div>""",1,True))
S.append(page(f"""<div class="wrap"><div class="k">① PRICE ACTION</div><h2>Bật khỏi đáy 11.050,<br>gặp vùng cản 15.000–16.000</h2>
<img class="chart" src="{img('c_pa.png')}"><ul>
<li><i>🔵</i>Đóng cửa giá trần 4 phiên 11, 14, 15 và 16/12. Dù vậy, giá vẫn thấp hơn 55% so với ngày 25/09 (33.000).</li>
<li><i>🟠</i>17/12 mở cửa 15.300, có lúc lên 15.400 rồi lùi về 14.800 (+1,7%): chưa đóng cửa được trong vùng cản.</li></ul></div>""",2))
S.append(page(f"""<div class="wrap"><div class="k">② KHỐI LƯỢNG LỊCH SỬ</div><h2>Khối lượng gấp 2,3 lần trung bình</h2>
<img class="chart" src="{img('c_vol.png')}"><ul>
<li><i>🔵</i>17/12 khớp 20,84 triệu cp, khoảng 313 tỷ đồng. Khối ngoại bán ròng khoảng 111 tỷ đồng trong 5 phiên.</li>
<li><i>📰</i>Từ 08/12, PNJ chạy chương trình chuyển đổi quyền lợi cho khách mua trước 01/12, không trả bằng tiền mặt.</li>
<li><i>🔎</i>Chưa thấy nguồn nào xác nhận nguyên nhân trực tiếp của đợt tăng.</li></ul></div>""",3).replace("Nguồn: SSI · Dữ liệu","Nguồn: SSI, HOSE, Dân trí, CafeF · Dữ liệu"))
S.append(page(f"""<div class="wrap"><div class="k">③ BÁO CÁO TÀI CHÍNH</div><h2>LNST cổ đông công ty mẹ theo quý</h2>
<img class="chart" src="{img('c_fin.png')}" style="margin-bottom:8px">
<div class="grid"><div class="card"><b>472 tỷ</b><span>LNST cổ đông mẹ 9 tháng 2026<br>(cùng kỳ 1.610 tỷ, −70,7%)</span></div>
<div class="card"><b>−257 tỷ</b><span>Q3/2026, quý lỗ thứ hai liên<br>tiếp (Q3/2025 lãi 496 tỷ)</span></div></div>
<p style="font-size:24px;color:#4B5563">Doanh thu thuần Q3/2026 đạt 6.995 tỷ đồng. Số liệu Q3 chưa kiểm toán. ĐHĐCĐ bất thường đã thông qua kế hoạch 2026 lỗ 6.271 tỷ, gồm dự phòng cho chính sách thu đổi (theo VnEconomy).</p></div>""",4).replace("Nguồn: SSI · Dữ liệu","Nguồn: SSI, VnEconomy · Dữ liệu"))
S.append(page("""<div class="wrap"><div class="k">④ ĐỊNH GIÁ & HIỆU QUẢ</div><h2>P/E 4,5 lần trông thấp,<br>nhưng cần đọc kỹ</h2>
<div class="grid"><div class="card"><b>~4,5x</b><span>P/E (giá 14.800 ÷ EPS 4 quý<br>gần nhất ~3.302đ)</span></div>
<div class="card"><b>~0,57x</b><span>P/B (giá trị sổ sách<br>~25.761đ/cp, Q3/2026)</span></div>
<div class="card"><b>12,4%</b><span>ROE 4 quý gần nhất</span></div><div class="card"><b>8,3%</b><span>ROA 4 quý gần nhất</span></div></div>
<p style="margin-top:20px">EPS 4 quý vẫn gồm Q4/2025 và Q1/2026 lãi lớn (tổng 2.685 tỷ), trong khi 2 quý gần nhất lỗ tổng 996 tỷ.</p>
<p style="margin-top:20px">Nếu công ty ghi nhận thêm dự phòng thu đổi theo kế hoạch, EPS và giá trị sổ sách sẽ giảm, P/E và P/B ở trên không còn phản ánh đúng.</p></div>""",5))
S.append(page("""<div class="wrap"><div class="k">KẾT LUẬN</div><h2>3 điều MarketPulse theo dõi tiếp</h2><ul>
<li><i>1️⃣</i><b>Vùng 15.000–16.000:</b> giá đóng cửa được trên vùng này, hay quay lại vùng đáy 10.700–12.950?</li>
<li><i>2️⃣</i><b>Khối lượng và khối ngoại:</b> thanh khoản có duy trì khi chuỗi trần đã dừng? Khối ngoại còn bán ròng không?</li>
<li><i>3️⃣</i><b>Thu đổi và đại hội:</b> chương trình chuyển đổi quyền lợi chạy đến 08/02/2027; chốt danh sách họp ĐHĐCĐ bất thường ngày 21/12; mức dự phòng ghi nhận trong Q4/2026.</li></ul>
<p style="margin-top:34px;color:#4B5563">Theo bạn, PNJ có vượt được vùng cản tháng 11? Bình luận bên dưới 👇</p></div>""",6).replace("Nguồn: SSI · Dữ liệu","Nguồn: SSI, HOSE, Dân trí · Dữ liệu"))
STORY=lambda b64: f"""<html><head><style>*{{margin:0}}body{{width:1080px;height:1920px;background:#0F1A33;font-family:'Be Vietnam Pro';position:relative;overflow:hidden}}
.t{{position:absolute;top:160px;width:100%;text-align:center;font:800 76px 'Be Vietnam Pro';color:#3B82F6}}
img{{position:absolute;left:80px;top:330px;width:920px}}.b{{position:absolute;top:1585px;width:100%;text-align:center;font:800 64px 'Be Vietnam Pro';color:#fff}}</style></head>
<body><div class="t">PHÂN TÍCH CỔ PHIẾU MỚI</div><img src="{b64}"><div class="b">Xem bài mới trên trang</div></body></html>"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        pg=await b.new_page(viewport={'width':1080,'height':1350})
        for i,h in enumerate(S,1):
            await pg.set_content(h); await pg.wait_for_timeout(300); await pg.screenshot(path=f'slide_{i}.png')
        await pg.set_viewport_size({'width':1080,'height':1920}); await pg.set_content(STORY(img('slide_1.png'))); await pg.wait_for_timeout(300); await pg.screenshot(path='story.jpg',type='jpeg',quality=92)
        await b.close()
asyncio.run(main())
