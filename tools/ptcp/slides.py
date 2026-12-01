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
.big{font:800 150px/1 'Be Vietnam Pro';color:#F87171;letter-spacing:-4px}
"""
FT='<div class="ft"><span>Nguồn: SSI · Dữ liệu đến 01/12/2026</span><span>Không phải khuyến nghị đầu tư</span></div>'
def page(body,n,dark=False):
    return f'<html><head><style>{CSS}</style></head><body class="{"dark" if dark else ""}"><div class="top"></div><div class="hd"><span>🔍 PHÂN TÍCH CỔ PHIẾU</span><span>MarketPulse.Vn · {n}/6</span></div>{body}{FT}</body></html>'
S=[]
S.append(page("""<div class="wrap" style="padding-top:110px"><div class="k" style="background:#1D5FD1;color:#fff">HDC · Phát triển nhà Bà Rịa – Vũng Tàu</div>
<div class="big">−15,6%</div><p style="font-size:34px;color:#9AA4B8;margin:10px 0 50px">sau 5 phiên (23/11 → 01/12)</p>
<h1>2 phiên giảm sàn liên tiếp,<br>giá về sát nền tháng 10.<br>Giữ được hay thủng?</h1>
<p style="color:#C9D1E0;margin-top:30px">Đọc 4 lớp dữ liệu: giá · khối lượng · lợi nhuận · định giá 👉</p></div>""",1,True))
S.append(page(f"""<div class="wrap"><div class="k">① PRICE ACTION</div><h2>Xóa gần 90% nhịp tăng,<br>về sát vùng nền cũ</h2>
<img class="chart" src="{img('c_pa.png')}"><ul>
<li><i>🔴</i>Từ đỉnh 13.300 (09/11) giá giảm 18,8%, xóa ~88% nhịp tăng bắt đầu từ 10.450 (20/10).</li>
<li><i>🔵</i>Giá 10.800 nằm ngay trên vùng nền 10.000–10.450, nơi nhịp tăng tháng 10 xuất phát.</li></ul></div>""",2))
S.append(page(f"""<div class="wrap"><div class="k">② KHỐI LƯỢNG LỊCH SỬ</div><h2>Bán mạnh nhất vào phiên sàn 26/11</h2>
<img class="chart" src="{img('c_vol.png')}"><ul>
<li><i>🔴</i>26/11: 7,35 triệu cp, gấp 2,2 lần TB 20 phiên trước đó (3,32 triệu).</li>
<li><i>🔵</i>30/11 và 01/12 khối lượng chỉ còn ~0,5 lần mức trung bình, giá vẫn nhích giảm.</li>
<li><i>📰</i>Chưa thấy tin cụ thể giải thích 2 phiên sàn. Cùng tuần, nhiều mã BĐS cũng giảm: CII −9,2%, NLG −8,1%, KDH −7,0%.</li></ul></div>""",3))
S.append(page(f"""<div class="wrap"><div class="k">③ BÁO CÁO TÀI CHÍNH</div><h2>LNST cổ đông công ty mẹ theo quý</h2>
<img class="chart" src="{img('c_fin.png')}" style="margin-bottom:8px">
<div class="grid"><div class="card"><b>+63,3%</b><span>Doanh thu thuần 9 tháng 2026<br>459 tỷ so với cùng kỳ</span></div>
<div class="card"><b style="color:#DC2626">−73,2%</b><span>LNST cổ đông mẹ 9 tháng 2026<br>163 tỷ so với cùng kỳ</span></div></div>
<p style="font-size:24px;color:#4B5563">Q3/2025 có lợi nhuận hoạt động 675 tỷ trên doanh thu 102 tỷ: nền so sánh cùng kỳ rất cao.</p></div>""",4))
S.append(page("""<div class="wrap"><div class="k">④ ĐỊNH GIÁ & HIỆU QUẢ</div><h2>Quý đột biến rời khỏi 4 quý:<br>P/E không còn "rẻ"</h2>
<div class="grid"><div class="card"><b>~12,9x</b><span>P/E (giá 10.800 ÷ EPS 4 quý<br>gần nhất ~840đ)</span></div>
<div class="card"><b>~0,83x</b><span>P/B (giá trị sổ sách<br>~12.936đ/cp, Q3/2026)</span></div>
<div class="card"><b>6,6%</b><span>ROE 4 quý gần nhất</span></div><div class="card"><b>3,3%</b><span>ROA 4 quý gần nhất</span></div></div>
<p style="margin-top:20px">Đến Q2/2026, EPS 4 quý còn ~2.909đ vì gồm cả Q3/2025. Sang Q3/2026 chỉ còn ~840đ, ROE từ ~23% xuống 6,6%. Giá dưới giá trị sổ sách, nhưng khả năng sinh lời hiện tại thấp hơn nhiều.</p></div>""",5))
S.append(page("""<div class="wrap"><div class="k">KẾT LUẬN</div><h2>3 điều MarketPulse theo dõi tiếp</h2><ul>
<li><i>1️⃣</i><b>Vùng 10.000–10.450:</b> giá giữ được nền tháng 10, hay thủng xuống dưới?</li>
<li><i>2️⃣</i><b>Khối lượng:</b> giá đi ngang với khối lượng thấp là dấu hiệu cân bằng; giảm tiếp kèm khối lượng tăng trở lại là áp lực bán còn.</li>
<li><i>3️⃣</i><b>Chuyển đổi trái phiếu HDC425001 đợt 1</b> (đã công bố ngày đăng ký cuối cùng) và lợi nhuận Q4/2026.</li></ul>
<p style="margin-top:34px;color:#4B5563">Theo bạn, HDC có giữ được nền 10.000–10.450? Bình luận bên dưới 👇</p></div>""",6))
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        pg=await b.new_page(viewport={'width':1080,'height':1350})
        for i,h in enumerate(S,1):
            await pg.set_content(h); await pg.wait_for_timeout(300); await pg.screenshot(path=f'slide_{i}.png')
        await b.close()
asyncio.run(main())
