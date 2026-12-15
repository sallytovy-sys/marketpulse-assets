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
FT='<div class="ft"><span>Nguồn: SSI · Dữ liệu đến 15/12/2026</span><span>Không phải khuyến nghị đầu tư</span></div>'
def page(body,n,dark=False):
    return f'<html><head><style>{CSS}</style></head><body class="{"dark" if dark else ""}"><div class="top"></div><div class="hd"><span>🔍 PHÂN TÍCH CỔ PHIẾU</span><span>MarketPulse.Vn · {n}/6</span></div>{body}{FT}</body></html>'
S=[]
S.append(page("""<div class="wrap" style="padding-top:110px"><div class="k" style="background:#1D5FD1;color:#fff">CMG · Tập đoàn Công nghệ CMC</div>
<div class="big">+20,3%</div><p style="font-size:34px;color:#9AA4B8;margin:10px 0 50px">sau 5 phiên (08/12 → 15/12)</p>
<h1>6 phiên trần trong 12 phiên,<br>giá lên cao nhất 3 tháng.<br>Đà còn đủ lực?</h1>
<p style="color:#C9D1E0;margin-top:30px">Đọc 4 lớp dữ liệu: giá · khối lượng · lợi nhuận · định giá 👉</p></div>""",1,True))
S.append(page(f"""<div class="wrap"><div class="k">① PRICE ACTION</div><h2>Vượt đỉnh cũ 23.700,<br>đóng cửa trần 24.250</h2>
<img class="chart" src="{img('c_pa.png')}"><ul>
<li><i>🔵</i>Từ đáy 15.900 (26/11), giá tăng 52,5% sau 13 phiên. Nhịp nghỉ 07–09/12 nằm trong vùng 19.200–20.750.</li>
<li><i>🟠</i>15/12 đóng cửa trên đỉnh cũ 22/09 (23.700). Phiên trần: 30/11, 03/12, 04/12, 10/12, 11/12 và 15/12.</li></ul></div>""",2))
S.append(page(f"""<div class="wrap"><div class="k">② KHỐI LƯỢNG LỊCH SỬ</div><h2>Khối lượng lên hẳn mặt bằng mới</h2>
<img class="chart" src="{img('c_vol.png')}"><ul>
<li><i>🔵</i>15/12 khớp 2,56 triệu cp, khoảng 60 tỷ đồng, gấp ~2,9 lần TB 20 phiên liền trước.</li>
<li><i>📰</i>Tin gần đây: khởi công CCS Hòa Lạc 3.446,6 tỷ (02/12); chốt quyền cổ tức cổ phiếu 10% ngày 24/12.</li>
<li><i>🔎</i>Chưa thấy nguồn nào xác nhận nguyên nhân trực tiếp của đợt tăng.</li></ul></div>""",3).replace("Nguồn: SSI · Dữ liệu","Nguồn: SSI, HOSE, Nhịp sống Kinh doanh · Dữ liệu"))
S.append(page(f"""<div class="wrap"><div class="k">③ BÁO CÁO TÀI CHÍNH</div><h2>LNST cổ đông công ty mẹ theo quý</h2>
<img class="chart" src="{img('c_fin.png')}" style="margin-bottom:8px">
<div class="grid"><div class="card"><b>258 tỷ</b><span>LNST cổ đông mẹ 3 quý đầu<br>2026 (cùng kỳ 264 tỷ, −2,2%)</span></div>
<div class="card"><b>−1,2%</b><span>Q3/2026 so với Q3/2025<br>(88,9 tỷ so với 90,0 tỷ)</span></div></div>
<p style="font-size:24px;color:#4B5563">Doanh thu thuần Q3/2026 đạt 2.579 tỷ, tăng 6,6%. Quý tính theo năm dương lịch; niên độ tài chính của CMC bắt đầu từ 01/04.</p></div>""",4))
S.append(page("""<div class="wrap"><div class="k">④ ĐỊNH GIÁ & HIỆU QUẢ</div><h2>P/E khoảng 14 lần,<br>ROE khoảng 12%</h2>
<div class="grid"><div class="card"><b>~14,4x</b><span>P/E (giá 24.250 ÷ EPS 4 quý<br>gần nhất ~1.687đ)</span></div>
<div class="card"><b>~1,7x</b><span>P/B (giá trị sổ sách<br>~14.522đ/cp, Q3/2026)</span></div>
<div class="card"><b>11,9%</b><span>ROE 4 quý gần nhất</span></div><div class="card"><b>3,7%</b><span>ROA 4 quý gần nhất</span></div></div>
<p style="margin-top:20px">Tổng nợ phải trả gấp ~1,6 lần vốn chủ (Q3/2026), cao hơn mức ~1,2 lần của Q3/2025. EPS và giá trị sổ sách trên chưa tính số cổ phiếu tăng thêm từ đợt cổ tức 10%.</p></div>""",5))
S.append(page("""<div class="wrap"><div class="k">KẾT LUẬN</div><h2>3 điều MarketPulse theo dõi tiếp</h2><ul>
<li><i>1️⃣</i><b>Vùng 23.700:</b> đỉnh cũ vừa bị vượt. Giá giữ được trên vùng này, hay quay lại vùng 19.200–20.750?</li>
<li><i>2️⃣</i><b>Khối lượng và ngày chốt quyền 24/12:</b> thanh khoản có duy trì? Giá tham chiếu sẽ được điều chỉnh kỹ thuật ở ngày giao dịch không hưởng quyền.</li>
<li><i>3️⃣</i><b>Lợi nhuận Q4/2026:</b> so với 134,5 tỷ của Q4/2025, trong lúc công ty đầu tư lớn và nợ phải trả tăng.</li></ul>
<p style="margin-top:34px;color:#4B5563">Theo bạn, CMG có giữ được vùng giá mới? Bình luận bên dưới 👇</p></div>""",6).replace("Nguồn: SSI · Dữ liệu","Nguồn: SSI, HOSE, Nhịp sống Kinh doanh · Dữ liệu"))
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
