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
FT='<div class="ft"><span>Nguồn: SSI · Dữ liệu đến 10/12/2026</span><span>Không phải khuyến nghị đầu tư</span></div>'
def page(body,n,dark=False):
    return f'<html><head><style>{CSS}</style></head><body class="{"dark" if dark else ""}"><div class="top"></div><div class="hd"><span>🔍 PHÂN TÍCH CỔ PHIẾU</span><span>MarketPulse.Vn · {n}/6</span></div>{body}{FT}</body></html>'
S=[]
S.append(page("""<div class="wrap" style="padding-top:110px"><div class="k" style="background:#1D5FD1;color:#fff">VPL · Công ty Cổ phần Vinpearl</div>
<div class="big">+8,2%</div><p style="font-size:34px;color:#9AA4B8;margin:10px 0 50px">sau 5 phiên (03/12 → 10/12)</p>
<h1>Thoát nền 2 tuần,<br>giá lên cao nhất 3 tháng.<br>Đi tiếp hay hụt hơi?</h1>
<p style="color:#C9D1E0;margin-top:30px">Đọc 4 lớp dữ liệu: giá · khối lượng · lợi nhuận · định giá 👉</p></div>""",1,True))
S.append(page(f"""<div class="wrap"><div class="k">① PRICE ACTION</div><h2>Vượt đỉnh cũ 97.500,<br>lên 103.100</h2>
<img class="chart" src="{img('c_pa.png')}"><ul>
<li><i>🔵</i>27/11–07/12 giá đi ngang trong vùng 92.000–96.100 (đóng cửa 94.500–96.000).</li>
<li><i>🟠</i>3 phiên 08–10/12 tăng liên tiếp, vượt đỉnh cũ 25/11 (97.000–97.500). Từ đáy 76.000 (14/10) giá đã tăng 35,7%.</li></ul></div>""",2))
S.append(page(f"""<div class="wrap"><div class="k">② KHỐI LƯỢNG LỊCH SỬ</div><h2>Khối lượng tăng dần theo giá</h2>
<img class="chart" src="{img('c_vol.png')}"><ul>
<li><i>🔵</i>08/12 ~1,0 lần, 09/12 ~1,4 lần, 10/12 ~1,8 lần TB 20 phiên (0,56 triệu cp).</li>
<li><i>💰</i>Giá trị khớp 10/12 khoảng 106 tỷ đồng; TB 20 phiên ~58 tỷ/phiên.</li>
<li><i>📰</i>MarketPulse chưa thấy tin cụ thể giải thích đợt tăng này.</li></ul></div>""",3))
S.append(page(f"""<div class="wrap"><div class="k">③ BÁO CÁO TÀI CHÍNH</div><h2>LNST cổ đông công ty mẹ theo quý</h2>
<img class="chart" src="{img('c_fin.png')}" style="margin-bottom:8px">
<div class="grid"><div class="card"><b>2.829 tỷ</b><span>LNST cổ đông mẹ<br>9 tháng 2026 (cùng kỳ 428 tỷ)</span></div>
<div class="card"><b>+283%</b><span>Q3/2026 so với Q3/2025<br>(649 tỷ so với 169 tỷ)</span></div></div>
<p style="font-size:24px;color:#4B5563">Q1/2026 có lợi nhuận khác lớn: LN trước thuế 1.819 tỷ, trong khi LN thuần từ HĐKD 91 tỷ. Doanh thu thuần Q3/2026 đạt 3.892 tỷ, tăng 25,5%.</p></div>""",4))
S.append(page("""<div class="wrap"><div class="k">④ ĐỊNH GIÁ & HIỆU QUẢ</div><h2>P/E cao, ROE một chữ số</h2>
<div class="grid"><div class="card"><b>~53,5x</b><span>P/E (giá 103.100 ÷ EPS 4 quý<br>gần nhất ~1.928đ)</span></div>
<div class="card"><b>~4,0x</b><span>P/B (giá trị sổ sách<br>~25.655đ/cp, Q3/2026)</span></div>
<div class="card"><b>8,4%</b><span>ROE 4 quý gần nhất</span></div><div class="card"><b>3,3%</b><span>ROA 4 quý gần nhất</span></div></div>
<p style="margin-top:20px">Tổng nợ phải trả gấp ~1,8 lần vốn chủ (Q3/2026). EPS 4 quý gần nhất có phần đóng góp từ lợi nhuận khác của Q1/2026, nên P/E tính theo lợi nhuận cốt lõi sẽ khác.</p></div>""",5))
S.append(page("""<div class="wrap"><div class="k">KẾT LUẬN</div><h2>3 điều MarketPulse theo dõi tiếp</h2><ul>
<li><i>1️⃣</i><b>Vùng 97.000–97.500:</b> đỉnh cũ vừa bị vượt. Giá giữ được trên vùng này, hay quay lại nền 92.000–96.100?</li>
<li><i>2️⃣</i><b>Khối lượng:</b> 3 phiên tăng đi kèm khối lượng tăng dần. Mức khớp trên trung bình có được duy trì?</li>
<li><i>3️⃣</i><b>Lợi nhuận Q4/2026:</b> so với 674 tỷ của Q4/2025, và tỷ trọng lợi nhuận từ hoạt động kinh doanh chính.</li></ul>
<p style="margin-top:34px;color:#4B5563">Theo bạn, VPL có giữ được vùng giá mới? Bình luận bên dưới 👇</p></div>""",6))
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
