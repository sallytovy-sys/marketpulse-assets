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
FT='<div class="ft"><span>Nguồn: SSI · Dữ liệu đến 30/11/2026</span><span>Không phải khuyến nghị đầu tư</span></div>'
def page(body,n,dark=False):
    return f'<html><head><style>{CSS}</style></head><body class="{"dark" if dark else ""}"><div class="top"></div><div class="hd"><span>🔍 PHÂN TÍCH CỔ PHIẾU</span><span>MarketPulse.Vn · {n}/6</span></div>{body}{FT}</body></html>'
S=[]
S.append(page("""<div class="wrap" style="padding-top:110px"><div class="k" style="background:#1D5FD1;color:#fff">KLB · Ngân hàng Kiên Long</div>
<div class="big">+27%</div><p style="font-size:34px;color:#9AA4B8;margin:10px 0 50px">chỉ sau 4 phiên (23/11 → 30/11)</p>
<h1>Dòng tiền lớn vừa quay lại.<br>Đây là sóng thật<br>hay chỉ là cú bật?</h1>
<p style="color:#C9D1E0;margin-top:30px">Đọc 4 lớp dữ liệu: giá · khối lượng · lợi nhuận · định giá 👉</p></div>""",1,True))
S.append(page(f"""<div class="wrap"><div class="k">① PRICE ACTION</div><h2>Thoát khỏi vùng tích lũy,<br>chạm ngay kháng cự cũ</h2>
<img class="chart" src="{img('c_pa.png')}"><ul>
<li><i>🔵</i>Cả tháng 11 giá đi ngang chặt 10.100–10.450: lực bán gần như cạn.</li>
<li><i>🟠</i>Giá hiện tại 13.000 nằm đúng vùng đỉnh tháng 9 (12.800–13.200), nơi từng bị bán mạnh.</li></ul></div>""",2))
S.append(page(f"""<div class="wrap"><div class="k">② KHỐI LƯỢNG LỊCH SỬ</div><h2>Thanh khoản tăng gấp ~14 lần</h2>
<img class="chart" src="{img('c_vol.png')}"><ul>
<li><i>📈</i>4 phiên gần nhất đều vượt đỉnh khối lượng cũ (18/9: 1,42 triệu cp).</li>
<li><i>⚠️</i>Lần trước (tháng 9), khối lượng đột biến tại 12.800–13.200 đi kèm một nhịp giảm kéo dài sau đó.</li></ul></div>""",3))
S.append(page(f"""<div class="wrap"><div class="k">③ BÁO CÁO TÀI CHÍNH</div><h2>Lợi nhuận sau thuế theo quý</h2>
<img class="chart" src="{img('c_fin.png')}" style="margin-bottom:8px">
<div class="grid"><div class="card"><b>+11,5%</b><span>LN trước thuế 9 tháng 2026<br>1.713 tỷ so với cùng kỳ</span></div>
<div class="card"><b style="color:#DC2626">−12,7%</b><span>LN trước thuế riêng Q3/2026<br>so với Q3/2025</span></div></div></div>""",4))
S.append(page("""<div class="wrap"><div class="k">④ ĐỊNH GIÁ & HIỆU QUẢ</div><h2>Rẻ so với khả năng sinh lời</h2>
<div class="grid"><div class="card"><b>~4,9x</b><span>P/E (giá 13.000 ÷ EPS 4 quý<br>gần nhất ~2.666đ)</span></div>
<div class="card"><b>~1,0x</b><span>P/B (giá trị sổ sách<br>~12.995đ/cp, Q3/2026)</span></div>
<div class="card"><b>22,0%</b><span>ROE 4 quý gần nhất</span></div><div class="card"><b>1,8%</b><span>ROA 4 quý gần nhất</span></div></div>
<p style="margin-top:20px">Với ROE trên 20%, mức giá quanh giá trị sổ sách là điểm thu hút dòng tiền. Nhưng lợi nhuận Q3 đi lùi cho thấy đà tăng trưởng đang chậm lại.</p></div>""",5))
S.append(page("""<div class="wrap"><div class="k">KẾT LUẬN</div><h2>3 điều MarketPulse theo dõi tiếp</h2><ul>
<li><i>1️⃣</i><b>Vùng 12.800–13.200:</b> giá vượt và đứng vững trên vùng này với khối lượng duy trì cao, hay bị bán ngược như tháng 9?</li>
<li><i>2️⃣</i><b>Khối lượng:</b> nếu giá chững lại mà khối lượng giảm dần là dấu hiệu tích lũy; giá giảm kèm khối lượng lớn là dấu hiệu chốt lời.</li>
<li><i>3️⃣</i><b>Lợi nhuận Q4/2026:</b> có lấy lại đà tăng sau quý 3 đi lùi?</li></ul>
<p style="margin-top:34px;color:#4B5563">Bạn nghĩ KLB sẽ vượt được đỉnh cũ? Bình luận bên dưới 👇</p></div>""",6))
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        pg=await b.new_page(viewport={'width':1080,'height':1350})
        for i,h in enumerate(S,1):
            await pg.set_content(h); await pg.wait_for_timeout(300); await pg.screenshot(path=f'slide_{i}.png')
        await b.close()
asyncio.run(main())
