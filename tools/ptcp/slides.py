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
.big{font:800 150px/1 'Be Vietnam Pro';color:#4ADE80;letter-spacing:-4px}.big.dn{color:#F87171}
"""
FT='<div class="ft"><span>Nguồn: SSI · Dữ liệu đến 24/12/2026</span><span>Không phải khuyến nghị đầu tư</span></div>'
def page(body,n,dark=False):
    return f'<html><head><style>{CSS}</style></head><body class="{"dark" if dark else ""}"><div class="top"></div><div class="hd"><span>🔍 PHÂN TÍCH CỔ PHIẾU</span><span>MarketPulse.Vn · {n}/6</span></div>{body}{FT}</body></html>'
S=[]
S.append(page("""<div class="wrap" style="padding-top:110px"><div class="k" style="background:#1D5FD1;color:#fff">VSC · Container Việt Nam (Viconship)</div>
<div class="big dn">−16,6%</div><p style="font-size:34px;color:#9AA4B8;margin:10px 0 50px">sau 5 phiên (17/12 → 24/12)</p>
<h1>Thủng nền giá 3 tuần,<br>về sát giá chào bán 10.000.<br>Chuyện gì đang diễn ra?</h1>
<p style="color:#C9D1E0;margin-top:30px">Đọc 4 lớp dữ liệu: giá · khối lượng · lợi nhuận · định giá 👉</p></div>""",1,True))
S.append(page(f"""<div class="wrap"><div class="k">① PRICE ACTION</div><h2>Rời nền 11.600–12.700,<br>đóng cửa thấp nhất 3 tháng</h2>
<img class="chart" src="{img('c_pa.png')}"><ul>
<li><i>🔴</i>Ba phiên giảm mạnh 21/12 (−6,6%), 23/12 (−4,4%) và 24/12 (−5,5%). Phiên 24/12 đóng cửa 10.300, đúng mức thấp nhất phiên.</li>
<li><i>🔵</i>Giá hiện cao hơn giá chào bán quyền mua 10.000đ khoảng 3%, thấp hơn đỉnh 15.100 (23/10) 31,8%.</li></ul></div>""",2))
S.append(page(f"""<div class="wrap"><div class="k">② KHỐI LƯỢNG LỊCH SỬ</div><h2>Phiên thủng nền có khối lượng<br>gấp 2,6 lần trung bình</h2>
<img class="chart" src="{img('c_vol.png')}"><ul>
<li><i>🔵</i>21/12 khớp 11,94 triệu cp, khoảng 139 tỷ đồng. Khối ngoại mua ròng nhẹ khoảng 2,5 tỷ đồng trong 5 phiên.</li>
<li><i>📰</i>17/12 UBCKNN cấp phép chào bán; ngày đăng ký cuối cùng 06/01/2027 cho cổ tức cổ phiếu 5% và quyền mua tỷ lệ 2:1, giá 10.000đ.</li>
<li><i>🔎</i>Đợt giảm diễn ra ngay sau các thông báo này; chưa thấy nguồn nào xác nhận nguyên nhân trực tiếp.</li></ul></div>""",3).replace("Nguồn: SSI · Dữ liệu","Nguồn: SSI, HOSE, ĐTCK, TBTCVN · Dữ liệu"))
S.append(page(f"""<div class="wrap"><div class="k">③ BÁO CÁO TÀI CHÍNH</div><h2>LNST cổ đông công ty mẹ theo quý</h2>
<img class="chart" src="{img('c_fin.png')}" style="margin-bottom:8px">
<div class="grid"><div class="card"><b>190 tỷ</b><span>LNST cổ đông mẹ 9 tháng 2026<br>(cùng kỳ 276 tỷ, −31,2%)</span></div>
<div class="card"><b>−9,4 tỷ</b><span>Q3/2026, phần cổ đông mẹ<br>(Q3/2025 lãi 79 tỷ)</span></div></div>
<p style="font-size:24px;color:#4B5563">Doanh thu Q3/2026 đạt 934,6 tỷ đồng (+10,7%). LNST toàn công ty 9 tháng 358 tỷ (−4,0%); phần chênh lệch thuộc cổ đông không kiểm soát. Q3 chưa kiểm toán; Q3/2025 tính từ số cả năm trừ 6 tháng và Q4.</p></div>""",4))
S.append(page("""<div class="wrap"><div class="k">④ ĐỊNH GIÁ & HIỆU QUẢ</div><h2>P/B dưới 1 lần,<br>nhưng ROE chỉ 4,7%</h2>
<div class="grid"><div class="card"><b>~15,1x</b><span>P/E (giá 10.300 ÷ EPS 4 quý<br>gần nhất ~681đ)</span></div>
<div class="card"><b>~0,69x</b><span>P/B (giá trị sổ sách<br>~14.872đ/cp, Q3/2026)</span></div>
<div class="card"><b>4,7%</b><span>ROE 4 quý gần nhất</span></div><div class="card"><b>1,7%</b><span>ROA 4 quý gần nhất</span></div></div>
<p style="margin-top:20px">Nợ phải trả/vốn chủ 1,32 lần (Q3/2026), từ 0,92 lần cùng kỳ. Theo ĐTCK, 1.581,85 tỷ trong số tiền huy động dự kiến dùng trả nợ gốc và lãi vay.</p>
<p style="margin-top:20px">Nếu hoàn tất 2 đợt phát hành, số cổ phiếu tăng khoảng 55% (374,4 → 580,3 triệu), nên EPS và giá trị sổ sách mỗi cổ phiếu sẽ thay đổi.</p></div>""",5).replace("Nguồn: SSI · Dữ liệu","Nguồn: SSI, ĐTCK · Dữ liệu"))
S.append(page("""<div class="wrap"><div class="k">KẾT LUẬN</div><h2>3 điều MarketPulse theo dõi tiếp</h2><ul>
<li><i>1️⃣</i><b>Mốc 10.000 và nền cũ:</b> giá đứng trên hay xuống dưới giá chào bán? Có quay lại được vùng 11.600–12.700?</li>
<li><i>2️⃣</i><b>Lịch quyền mua:</b> đăng ký cuối cùng 06/01/2027; chuyển nhượng quyền 13/01–16/02; đăng ký, nộp tiền 13/01–22/02/2027.</li>
<li><i>3️⃣</i><b>BCTC Q4/2026:</b> lợi nhuận phần cổ đông công ty mẹ sau quý lỗ Q3, và quy mô nợ phải trả.</li></ul>
<p style="margin-top:34px;color:#4B5563">Theo bạn, giá chào bán 10.000đ có phải mốc quan trọng với VSC? Bình luận bên dưới 👇</p></div>""",6).replace("Nguồn: SSI · Dữ liệu","Nguồn: SSI, TBTCVN, DNPL · Dữ liệu"))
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
