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
FT='<div class="ft"><span>Nguồn: SSI · Dữ liệu đến 03/12/2026</span><span>Không phải khuyến nghị đầu tư</span></div>'
def page(body,n,dark=False):
    return f'<html><head><style>{CSS}</style></head><body class="{"dark" if dark else ""}"><div class="top"></div><div class="hd"><span>🔍 PHÂN TÍCH CỔ PHIẾU</span><span>MarketPulse.Vn · {n}/6</span></div>{body}{FT}</body></html>'
S=[]
S.append(page("""<div class="wrap" style="padding-top:110px"><div class="k" style="background:#1D5FD1;color:#fff">NVL · Địa ốc No Va (Novaland)</div>
<div class="big">+16,4%</div><p style="font-size:34px;color:#9AA4B8;margin:10px 0 50px">sau 5 phiên (26/11 → 03/12)</p>
<h1>Từ đáy 3 tháng 8.850,<br>giá hồi về sát nền cũ.<br>Hồi phục thật hay nhịp bật?</h1>
<p style="color:#C9D1E0;margin-top:30px">Đọc 4 lớp dữ liệu: giá · khối lượng · lợi nhuận · định giá 👉</p></div>""",1,True))
S.append(page(f"""<div class="wrap"><div class="k">① PRICE ACTION</div><h2>Hồi chữ V, chạm cận dưới<br>vùng đi ngang tháng 11</h2>
<img class="chart" src="{img('c_pa.png')}"><ul>
<li><i>🔴</i>Từ 10.300 (19/11) giá giảm 14,1% xuống 8.850 (26/11), mức đóng cửa thấp nhất 3 tháng.</li>
<li><i>🟠</i>5 phiên sau hồi 16,4%, về lại 10.300: cận dưới vùng 10.250–10.550, ngay trên giá chào bán thêm 10.000đ.</li></ul></div>""",2))
S.append(page(f"""<div class="wrap"><div class="k">② KHỐI LƯỢNG LỊCH SỬ</div><h2>Giá hồi, nhưng khối lượng thấp hơn</h2>
<img class="chart" src="{img('c_vol.png')}"><ul>
<li><i>🔵</i>5 phiên hồi: TB 11,1 triệu cp/phiên, ~0,7 lần TB 20 phiên trước đó (15,8 triệu).</li>
<li><i>📈</i>03/12: 16,4 triệu cp, phiên duy nhất vượt mức TB, giá +2,0% khi VN-Index −1,2%.</li>
<li><i>📰</i>Chưa thấy tin cụ thể giải thích đợt hồi. Tin gần nhất 30/11: HĐQT thông qua thế chấp vốn góp tại Địa ốc Gia Huy.</li></ul></div>""",3))
S.append(page(f"""<div class="wrap"><div class="k">③ BÁO CÁO TÀI CHÍNH</div><h2>LNST cổ đông công ty mẹ theo quý</h2>
<img class="chart" src="{img('c_fin.png')}" style="margin-bottom:8px">
<div class="grid"><div class="card"><b>2.989 tỷ</b><span>LNST cổ đông mẹ<br>9 tháng 2026</span></div>
<div class="card"><b>4 quý</b><span>lãi liên tiếp<br>(Q4/2025 → Q3/2026)</span></div></div>
<p style="font-size:24px;color:#4B5563">Q4/2025 lãi 3.226 tỷ trên doanh thu thuần 1.568 tỷ. Q3/2026 doanh thu thuần 5.120 tỷ, cao nhất trong các quý có số liệu.</p></div>""",4))
S.append(page("""<div class="wrap"><div class="k">④ ĐỊNH GIÁ & HIỆU QUẢ</div><h2>P/B thấp, đòn bẩy cao</h2>
<div class="grid"><div class="card"><b>~4,1x</b><span>P/E (giá 10.300 ÷ EPS 4 quý<br>gần nhất ~2.498đ)</span></div>
<div class="card"><b>~0,57x</b><span>P/B (giá trị sổ sách<br>~18.014đ/cp, Q3/2026)</span></div>
<div class="card"><b>13,1%</b><span>ROE 4 quý gần nhất</span></div><div class="card"><b>2,4%</b><span>ROA 4 quý gần nhất</span></div></div>
<p style="margin-top:20px">Tổng nợ phải trả gấp ~2,9 lần vốn chủ (Q3/2026). Số cổ phiếu đang thay đổi (chuyển đổi trái phiếu, chào bán tối đa ~800,7 triệu cp mới), nên EPS và giá trị sổ sách mỗi cổ phiếu có thể thay đổi.</p></div>""",5))
S.append(page("""<div class="wrap"><div class="k">KẾT LUẬN</div><h2>3 điều MarketPulse theo dõi tiếp</h2><ul>
<li><i>1️⃣</i><b>Vùng 10.250–10.550:</b> giá vượt lên đứng vững trong vùng đi ngang tháng 11, hay bị đẩy ngược về dưới 10.000?</li>
<li><i>2️⃣</i><b>Khối lượng:</b> đợt hồi đến nay đi kèm khối lượng thấp hơn trung bình. Khối lượng có tăng theo nếu giá vượt vùng cũ?</li>
<li><i>3️⃣</i><b>Đợt chào bán ~800,7 triệu cp giá 10.000đ</b> (UBCKNN gia hạn đến 11/1/2027) và lợi nhuận Q4/2026.</li></ul>
<p style="margin-top:34px;color:#4B5563">Theo bạn, NVL có lấy lại được vùng đi ngang tháng 11? Bình luận bên dưới 👇</p></div>""",6))
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        pg=await b.new_page(viewport={'width':1080,'height':1350})
        for i,h in enumerate(S,1):
            await pg.set_content(h); await pg.wait_for_timeout(300); await pg.screenshot(path=f'slide_{i}.png')
        await b.close()
asyncio.run(main())
