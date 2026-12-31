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
FT='<div class="ft"><span>Nguồn: SSI · Dữ liệu đến 31/12/2026</span><span>Không phải khuyến nghị đầu tư</span></div>'
def page(body,n,dark=False):
    return f'<html><head><style>{CSS}</style></head><body class="{"dark" if dark else ""}"><div class="top"></div><div class="hd"><span>🔍 PHÂN TÍCH CỔ PHIẾU</span><span>MarketPulse.Vn · {n}/6</span></div>{body}{FT}</body></html>'
S=[]
S.append(page("""<div class="wrap" style="padding-top:110px"><div class="k" style="background:#1D5FD1;color:#fff">VBB · Ngân hàng TMCP Việt Nam Thương Tín (Vietbank)</div>
<div class="big">+20,1%</div><p style="font-size:34px;color:#9AA4B8;margin:10px 0 50px">sau 5 phiên (24/12 → 31/12)</p>
<h1>3 phiên trần liên tiếp,<br>thanh khoản tăng đột biến.<br>Chuyện gì đang diễn ra?</h1>
<p style="color:#C9D1E0;margin-top:30px">Đọc 4 lớp dữ liệu: giá · khối lượng · lợi nhuận · định giá 👉</p></div>""",1,True))
S.append(page(f"""<div class="wrap"><div class="k">① PRICE ACTION</div><h2>Bứt khỏi vùng 10.700–11.650,<br>đóng cửa cao nhất từ 05/10</h2>
<img class="chart" src="{img('c_pa.png')}"><ul>
<li><i>🟢</i>29/12 (+6,8%), 30/12 (+6,8%), 31/12 (+6,7%) đều đóng cửa tại giá trần. Phiên 31/12 khớp toàn bộ ở 13.450.</li>
<li><i>🔵</i>Giá cao hơn giá chào bán quyền mua 10.000đ khoảng 34,5%, cao hơn đỉnh vùng đi ngang 11.650 khoảng 15,5%.</li></ul></div>""",2).replace("Nguồn: SSI · Dữ liệu","Nguồn: SSI (giá điều chỉnh) · Dữ liệu"))
S.append(page(f"""<div class="wrap"><div class="k">② KHỐI LƯỢNG LỊCH SỬ</div><h2>Từ vài chục nghìn cp/phiên<br>lên hàng chục triệu cp</h2>
<img class="chart" src="{img('c_vol.png')}"><ul>
<li><i>🔵</i>Hai phiên 29–30/12 khớp 27,6 triệu cp, khoảng 324 tỷ đồng. Phiên 31/12 chỉ khớp 238.100 cp, tất cả tại giá trần.</li>
<li><i>📰</i>30/12 Chủ tịch HĐQT Dương Nhất Nguyên đăng ký mua 14,2 triệu cp qua quyền mua, giá 10.000đ (05–14/01/2027), công bố sau phiên trần đầu tiên.</li>
<li><i>🔎</i>MarketPulse chưa thấy tin cụ thể nào xác nhận nguyên nhân đợt tăng.</li></ul></div>""",3).replace("Nguồn: SSI · Dữ liệu","Nguồn: SSI, HOSE, CafeF, Markettimes · Dữ liệu"))
S.append(page(f"""<div class="wrap"><div class="k">③ BÁO CÁO TÀI CHÍNH</div><h2>LNST cổ đông công ty mẹ theo quý</h2>
<img class="chart" src="{img('c_fin.png')}" style="margin-bottom:8px">
<div class="grid"><div class="card"><b>1.050 tỷ</b><span>LNST cổ đông mẹ 9 tháng 2026<br>(cùng kỳ 690 tỷ, +52,2%)</span></div>
<div class="card"><b>299 tỷ</b><span>Q3/2026<br>(Q3/2025: 280 tỷ, +6,8%)</span></div></div>
<p style="font-size:24px;color:#4B5563">Lợi nhuận trước thuế 9 tháng 1.320,6 tỷ, khoảng 77,7% kế hoạch năm 1.700 tỷ (đã điều chỉnh giảm từ 2.100 tỷ, theo VnEconomy). Số Q3/2026 chưa kiểm toán.</p></div>""",4).replace("Nguồn: SSI · Dữ liệu","Nguồn: SSI, VnEconomy · Dữ liệu"))
S.append(page("""<div class="wrap"><div class="k">④ ĐỊNH GIÁ & HIỆU QUẢ</div><h2>P/E ~10 lần, P/B ~1,2 lần<br>sau 3 phiên trần</h2>
<div class="grid"><div class="card"><b>~10,0x</b><span>P/E (giá 13.450 ÷ EPS 4 quý<br>gần nhất ~1.339đ)</span></div>
<div class="card"><b>~1,21x</b><span>P/B (giá trị sổ sách<br>~11.084đ/cp, Q3/2026)</span></div>
<div class="card"><b>12,2%</b><span>ROE 4 quý gần nhất</span></div><div class="card"><b>0,78%</b><span>ROA 4 quý gần nhất</span></div></div>
<p style="margin-top:20px">Giá chào bán quyền mua 10.000đ thấp hơn thị giá 31/12 khoảng 25,7%.</p>
<p style="margin-top:20px">Nếu phân phối hết 296,1 triệu cp mới (tỷ lệ 100:25), số cổ phiếu tăng 25% (1,18 → 1,48 tỷ cp), nên EPS và giá trị sổ sách mỗi cổ phiếu sẽ thay đổi.</p></div>""",5).replace("Nguồn: SSI · Dữ liệu","Nguồn: SSI, ĐTCK · Dữ liệu"))
S.append(page("""<div class="wrap"><div class="k">KẾT LUẬN</div><h2>3 điều MarketPulse theo dõi tiếp</h2><ul>
<li><i>1️⃣</i><b>Thanh khoản sau chuỗi trần:</b> duy trì hay quay về mức vài chục nghìn cp/phiên như trước 24/12? Giá giữ được trên vùng 10.700–11.650?</li>
<li><i>2️⃣</i><b>Lịch quyền mua:</b> chuyển nhượng quyền đến 11/01/2027; đăng ký, nộp tiền đến 15/01/2027; hạn phân phối 28/01/2027.</li>
<li><i>3️⃣</i><b>BCTC Q4/2026:</b> lợi nhuận cả năm so với kế hoạch trước thuế 1.700 tỷ.</li></ul>
<p style="margin-top:34px;color:#4B5563">Theo bạn, thanh khoản của VBB có duy trì được sau 3 phiên trần? Bình luận bên dưới 👇</p></div>""",6).replace("Nguồn: SSI · Dữ liệu","Nguồn: SSI, VnEconomy, CafeF · Dữ liệu"))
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
