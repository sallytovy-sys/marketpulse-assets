# Chuyện F0 tập 13–26 (bản soạn 01/12/2026, CHỜ SALLY DUYỆT).
# Dựng ảnh: python3 chuyen-f0/eps3.py chuyen-f0   (cần /home/claude/post/mascot.py = chuyen-f0/mascot.py, /home/claude/story/icon.png = tools/icon.png, font trong /root/.fonts)
import asyncio, sys, os
HERE=os.path.dirname(os.path.abspath(__file__))
src=open(os.path.join(HERE,'eps2.py')).read().split('\nEPS={}')[0]
__file__=os.path.join(HERE,'eps2.py')
exec(src)
OUT=sys.argv[1] if len(sys.argv)>1 else '/home/claude/story'
ONLY=sys.argv[2].split(',') if len(sys.argv)>2 else None
EPS={}
def news(t,top='📰 TIN NÓNG',w=440): return f'<div style="width:{w}px;background:#fff;border:6px solid {INK};border-radius:30px;padding:24px 28px"><div style="font-size:22px;color:#6B6375;font-weight:700">{top}</div><div style="font-family:Anton;font-size:44px;line-height:1.15;margin-top:10px">{t}</div></div>'
def big(t,c,fs=110): return f'<div style="font-family:Anton;font-size:{fs}px;color:{c};line-height:1">{t}</div>'
def txt(t,fs=30,mt=18): return f'<div style="margin-top:{mt}px;font-size:{fs}px;font-weight:700;line-height:1.35">{t}</div>'
def ttl(t): return f'<div style="font-weight:700;font-size:30px">{t}</div>'
def bars(items,h=300):
    mx=max(v for _,v,_ in items); out=''
    for lab,v,c in items:
        out+=f'<div style="text-align:center;width:130px"><div style="font-family:Anton;font-size:30px;margin-bottom:6px">{lab[1]}</div><div style="height:{int(h*v/mx)}px;background:{c};border-radius:14px 14px 0 0"></div><div style="font-weight:700;font-size:22px;margin-top:8px">{lab[0]}</div></div>'
    return f'<div style="display:flex;gap:22px;align-items:flex-end;margin-top:20px">{out}</div>'
ORG='#B45309'

# ---------- TẬP 13: BÌNH QUÂN GIÁ XUỐNG (Minh) ----------
head,foot,pg=ep('CHUYỆN F0 · TẬP 13'); S=[]; SH='#0E7490'
S.append(cover(head,foot,f'CÀNG GIẢM<br>CÀNG <span style="color:{RED}">MUA THÊM</span>,<br>TÔI DỒN<br><span style="color:{RED}">300 TRIỆU</span> 1 MÃ',person('m','shock',1.55,SH),card('📉 Giá vốn của Minh','27.700đ','Giá hiện tại 15.000đ',RED)))
S.append(pg(2,left(ttl('Lần mua đầu tiên')+kv([('Giá mua','40.000đ','a'),('Số tiền','100 triệu','b'),('Số cổ phiếu','2.500 cp','d')]))+who('m','happy',SH)+bub('"Doanh nghiệp<br>tốt, giảm là<br>cơ hội!"','right:40px;top:60px',w=300),
 'Minh mua cổ phiếu M giá <b>40.000đ</b>, hết <b>100 triệu</b>. Vài tuần sau giá giảm. "Giảm là cơ hội, mua thêm cho giá vốn thấp xuống."'))
S.append(pg(3,left(line('20,40 160,130 300,220 460,300',dot(20,40,ORG,'40.000',90)+dot(160,130,ORG,'30.000',180)+dot(300,220,ORG,'20.000',270)+dot(460,300,RED,'15.000',350)),60,520)+who('m','sad',SH),
 'Minh mua thêm <b>100 triệu ở 30.000đ</b>, rồi <b>100 triệu nữa ở 20.000đ</b>. Giá vốn còn 27.700đ, nhưng giá tiếp tục giảm về <b>15.000đ</b>.'))
S.append(pg(4,left(ttl('Tài khoản của Minh')+kv([('Tổng vốn bỏ ra','300 triệu','a'),('Tổng số cổ phiếu','10.833 cp','b'),('Giá trị ở 15.000đ','162,5 triệu','d')])+big('−46%',RED,96)+txt('Một mã chiếm toàn bộ tài khoản.'))+who('m','shock',SH),
 'Mỗi lần mua thêm, Minh <b>dồn thêm tiền vào đúng một mã đang đi xuống</b>. Khoản lỗ không nhỏ đi, mà <b>lớn lên theo số tiền bỏ vào</b>.'))
S.append(pg(5,left(ttl('Trước khi mua thêm khi giá giảm:')+kv([('Doanh nghiệp có xấu đi không?','?','a'),('Mã này đã chiếm bao nhiêu % vốn?','?','b'),('Mua thêm có trong kế hoạch từ đầu?','?','d')]))+mascot('"Giá vốn thấp<br>hơn không có<br>nghĩa là rủi ro<br>thấp hơn."',50),
 'Mua thêm khi giá giảm chỉ hợp lý khi có <b>kế hoạch từ trước</b> và lý do mua vẫn còn đúng. Mua chỉ để "kéo giá vốn" là <b>gom thêm rủi ro</b>.'))
S.append(final(head,foot,'ĐỪNG<br><span style="color:'+RED+'">GỒNG BẰNG</span><br>TIỀN MỚI','Trước khi “bình quân giá xuống”, F0 nên nhớ:',['Hỏi vì sao giá giảm, không chỉ giảm bao nhiêu','Đặt giới hạn tỷ trọng cho mỗi mã','Mua thêm theo kế hoạch, không theo cảm xúc','Giá vốn thấp hơn ≠ rủi ro thấp hơn'],RED,'Gửi cho người bạn hay<br>“giảm là mua thêm” 📉'))
EPS['tap13']=S

# ---------- TẬP 14: CỔ PHIẾU 5.000Đ CÓ RẺ? (Tú) ----------
head,foot,pg=ep('CHUYỆN F0 · TẬP 14'); S=[]; SH='#7C3AED'
S.append(cover(head,foot,f'CỔ PHIẾU<br><span style="color:{GRN}">5.000 ĐỒNG</span><br>RẺ HƠN CỔ<br>PHIẾU <span style="color:{RED}">50.000</span>?',person('f','excited',1.55,SH,'#3F2A1E'),card('🛒 Tú nghĩ','“Rẻ như<br>cốc trà đá”','Mua 2.000 cp mã A',GRN)))
S.append(pg(2,left(ttl('Với 10 triệu đồng, Tú thấy:')+kv([('Mã A · 5.000đ','2.000 cp','b'),('Mã B · 50.000đ','200 cp','a')])+txt('"Nhiều cổ phiếu hơn = lãi nhiều hơn!"',34))+who('f','happy',SH,'#3F2A1E')+bub('"Mua mã<br>rẻ cho<br>được nhiều!"','right:40px;top:60px',w=290),
 'Tú có <b>10 triệu</b>. Mã A giá <b>5.000đ</b>, mã B giá <b>50.000đ</b>. "Mã A rẻ quá, mua được tận 2.000 cổ phiếu." Tú chọn mã A.'))
S.append(pg(3,left(ttl('Nhìn vào lợi nhuận mỗi cổ phiếu (EPS):')+kv([('Mã A: EPS 100đ','P/E = 50','d'),('Mã B: EPS 5.000đ','P/E = 10','b')])+txt('Mỗi đồng lợi nhuận, mã A đắt gấp 5 lần.'))+who('f','shock',SH,'#3F2A1E'),
 'Giá "rẻ" chưa nói lên điều gì. Mã A mỗi năm chỉ lãi <b>100đ/cổ phiếu</b>, mã B lãi <b>5.000đ</b>. Tính theo lợi nhuận, mã A mới là mã <b>đắt</b>.'))
S.append(pg(4,left(line('10,80 140,120 260,180 370,250 480,290',dot(10,80,ORG,'5.000đ',130)+dot(480,290,RED,'3.000đ',260)),60,520)+who('f','sad',SH,'#3F2A1E'),
 'Ba tháng sau, mã A về <b>3.000đ</b>. 10 triệu của Tú còn <b>6 triệu (−40%)</b>. Dù 2.000 hay 200 cổ phiếu, <b>% giảm mới quyết định số tiền mất</b>.'))
S.append(pg(5,left(ttl('Để biết đắt hay rẻ, xem:')+kv([('P/E: giá so với lợi nhuận','✓','a'),('P/B: giá so với tài sản','✓','b'),('Vốn hóa: cả công ty đáng bao nhiêu','✓','d')]))+mascot('"Rẻ hay đắt nằm<br>ở định giá,<br>không nằm ở<br>con số giá."',50),
 'Thị giá chỉ là <b>giá trị công ty chia cho số cổ phiếu</b>. Công ty nhiều cổ phiếu thì giá mỗi cổ phiếu thấp, <b>không có nghĩa là rẻ</b>.'))
S.append(final(head,foot,'GIÁ THẤP<br><span style="color:'+GRN+'">CHƯA CHẮC</span><br>LÀ RẺ','Trước khi mua vì “giá rẻ”, F0 nên nhớ:',['Nhìn P/E, P/B, không chỉ thị giá','Cùng số tiền thì % tăng giảm mới quan trọng','Cổ phiếu giá thấp thường biến động mạnh','So với doanh nghiệp cùng ngành'],GRN,'Gửi cho người bạn mê<br>“cổ phiếu trà đá” 🧋'))
EPS['tap14']=S

# ---------- TẬP 15: MUA ĐỂ ĂN CỔ TỨC (Hải) ----------
head,foot,pg=ep('CHUYỆN F0 · TẬP 15'); S=[]; SH='#15803D'
S.append(cover(head,foot,f'MUA ĐỂ<br>“ĂN” <span style="color:{GRN}">CỔ TỨC</span>,<br>SÁNG HÔM SAU<br>GIÁ <span style="color:{RED}">BỊ TRỪ</span>',person('m','shock',1.55,SH),card('💰 Cổ tức tiền mặt','2.000đ/cp','Giá mở cửa −2.000đ',RED)))
S.append(pg(2,f'<div style="position:absolute;left:60px;top:60px">{news("Công ty H trả cổ tức tiền mặt 2.000đ/cổ phiếu","📰 THÔNG BÁO")}</div>'+who('m','excited',SH)+bub('"Mua ngay,<br>lãi 6,7%<br>trong 1 đêm!"','right:40px;top:60px',w=300),
 'Hải đọc tin công ty H trả cổ tức <b>2.000đ/cổ phiếu</b>, giá đang <b>30.000đ</b>. "Lãi 6,7% chỉ sau 1 đêm!" Hải mua <b>1.000 cổ phiếu</b> trước ngày GDKHQ.'))
S.append(pg(3,left(ttl('Ngày giao dịch không hưởng quyền (GDKHQ)')+kv([('Giá hôm trước','30.000đ','a'),('Giá tham chiếu GDKHQ','28.000đ','b'),('Được điều chỉnh giảm','−2.000đ','d')]))+who('m','shock',SH),
 'Sáng ngày GDKHQ, giá tham chiếu được <b>điều chỉnh giảm đúng 2.000đ</b>, còn 28.000đ. Phần cổ tức đã "rời" khỏi giá cổ phiếu.'))
S.append(pg(4,left(ttl('Tài sản của Hải sau GDKHQ')+kv([('Cổ phiếu: 1.000 × 28.000đ','28 triệu','a'),('Cổ tức sau thuế 5%','1,9 triệu','b'),('Tổng (chưa tính phí)','29,9 triệu','d')])+txt('Bỏ ra 30 triệu, sau 1 đêm còn 29,9 triệu.'))+who('m','sad',SH),
 'Cổ tức còn bị <b>trừ thuế 5%</b>, vài tuần sau mới về tài khoản. Cộng lại, Hải <b>không lãi đồng nào</b>, còn mất thêm phí mua bán.'))
S.append(pg(5,left(ttl('Cổ tức tốt là khi:')+kv([('Đều đặn qua nhiều năm','✓','a'),('Đến từ lợi nhuận và dòng tiền thật','✓','b'),('Doanh nghiệp vẫn tăng trưởng','✓','d')]))+mascot('"Cổ tức là chuyển<br>tiền từ túi trái<br>sang túi phải,<br>nếu chỉ giữ 1 đêm."',40),
 'Cổ tức có giá trị với người <b>nắm giữ dài hạn</b> một doanh nghiệp làm ăn tốt. Mua 1 đêm để "ăn cổ tức" thì <b>giá đã trừ sẵn phần đó</b>.'))
S.append(final(head,foot,'CỔ TỨC<br><span style="color:'+GRN+'">KHÔNG PHẢI</span><br>TIỀN CHO KHÔNG','Trước khi mua để nhận cổ tức, F0 nên nhớ:',['Ngày GDKHQ giá bị điều chỉnh giảm tương ứng','Cổ tức tiền mặt bị trừ thuế 5%','Tiền về sau vài tuần, cộng thêm phí giao dịch','Xem cổ tức đều đặn nhiều năm, không chỉ 1 lần'],GRN,'Gửi cho người bạn định<br>“lướt cổ tức” 💰'))
EPS['tap15']=S

# ---------- TẬP 16: GỠ LỖ (Long) ----------
head,foot,pg=ep('CHUYỆN F0 · TẬP 16'); S=[]; SH='#9F1239'
S.append(cover(head,foot,f'LỖ <span style="color:{RED}">20 TRIỆU</span>,<br>TÔI VÀO LỆNH<br>TO HƠN ĐỂ<br>“<span style="color:{RED}">GỠ</span>”',person('m','shock',1.55,SH),app('153 triệu','−23,5%',RED)))
S.append(pg(2,left(ttl('Tài khoản 200 triệu của Long')+kv([('Mã X: cắt lỗ','−20 triệu','d'),('Còn lại','180 triệu','a')]))+who('m','sad',SH)+bub('"Tuần này<br>phải gỡ lại<br>bằng được!"','right:40px;top:60px',w=300),
 'Long bán cắt lỗ mã X, mất <b>20 triệu</b>. Tối đó Long không ngủ được: "Phải gỡ lại ngay trong tuần này."'))
S.append(pg(3,left(ttl('Sáng hôm sau')+kv([('Mã Y (chưa tìm hiểu)','All-in','b'),('Số tiền','180 triệu','a'),('Lý do','"Đang có sóng"','d')]))+who('m','excited',SH),
 'Sáng hôm sau, Long dồn <b>toàn bộ 180 triệu</b> vào mã Y vì thấy trên nhóm nói "đang có sóng". Long chưa kịp đọc gì về công ty Y.'))
S.append(pg(4,left(ttl('Mã Y giảm 15%')+kv([('Lỗ lần 1','−20 triệu','a'),('Lỗ lần 2: 180tr × 15%','−27 triệu','b'),('Tài khoản còn','153 triệu','d')])+big('−23,5%',RED,90))+who('m','shock',SH),
 'Mã Y giảm 15%. Lần này Long mất <b>27 triệu</b>, nhiều hơn lần đầu. Tổng cộng tài khoản đã <b>mất 47 triệu</b> chỉ trong vài ngày.'))
S.append(pg(5,left(ttl('Sau một khoản lỗ lớn:')+kv([('Nghỉ giao dịch 1–2 ngày','✓','a'),('Viết lại: mình sai ở đâu?','✓','b'),('Không tăng khối lượng để gỡ','✓','d')]))+mascot('"Thị trường không<br>nợ bạn khoản lỗ<br>nào cả."',60),
 'Muốn "gỡ" là cảm xúc rất thật, nhưng <b>lệnh đặt khi đang tức giận</b> thường to hơn, vội hơn và ít tìm hiểu hơn. Đó là lúc dễ mất thêm.'))
S.append(final(head,foot,'ĐỪNG<br><span style="color:'+RED+'">TRẢ THÙ</span><br>THỊ TRƯỜNG','Sau một lệnh lỗ, F0 nên nhớ:',['Dừng lại, đừng vào lệnh ngay trong cơn tức','Không tăng tiền để gỡ nhanh','Mỗi lệnh mới cần lý do riêng của nó','Chấp nhận lỗ nhỏ để không lỗ lớn'],RED,'Gửi cho người bạn đang<br>“quyết gỡ trong tuần” 😤'))
EPS['tap16']=S

# ---------- TẬP 17: THANH KHOẢN (Nam) ----------
head,foot,pg=ep('CHUYỆN F0 · TẬP 17'); S=[]; SH='#334155'
S.append(cover(head,foot,f'MUA THÌ <span style="color:{GRN}">DỄ</span>,<br>ĐẾN LÚC BÁN<br><span style="color:{RED}">KHÔNG AI</span><br>MUA CẢ',person('m','shock',1.55,SH),card('📊 Mã Z · khớp lệnh TB','3.000 cp/ngày','Nam đang giữ 20.000 cp',RED)))
S.append(pg(2,left(ttl('Nam mua mã Z')+kv([('Giá mua','10.000đ','a'),('Khối lượng','20.000 cp','b'),('Số tiền','200 triệu','d')]))+who('m','happy',SH)+bub('"Ít người<br>biết, sắp<br>tăng mạnh!"','right:40px;top:60px',w=290),
 'Nam mua <b>20.000 cổ phiếu Z</b> giá 10.000đ. Mã này ít người giao dịch, mỗi ngày chỉ khớp khoảng <b>3.000 cổ phiếu</b>. Nam không để ý điều đó.'))
S.append(pg(3,left(ttl('Bảng giá khi có tin xấu')+kv([('Bên mua: 9.300đ','500 cp','b'),('Bên mua: 9.000đ','800 cp','a'),('Nam cần bán','20.000 cp','d')]))+who('m','shock',SH),
 'Công ty Z có tin xấu. Nam muốn bán, nhưng bên mua chỉ có <b>vài trăm cổ phiếu</b>, giá ngày càng thấp. Bán được chút nào, giá lại tụt chút đó.'))
S.append(pg(4,left(ttl('Nam mất 2 tuần để bán hết')+kv([('Giá bán trung bình','8.000đ','a'),('Thu về','160 triệu','b'),('Lỗ','−40 triệu','d')])+big('−20%',RED,96))+who('m','sad',SH),
 'Nam mất <b>2 tuần</b> mới bán hết, giá trung bình chỉ <b>8.000đ</b>. Mất 40 triệu, phần lớn vì <b>không có đủ người mua</b> đúng lúc cần bán.'))
S.append(pg(5,left(ttl('Trước khi mua, xem:')+kv([('Khối lượng khớp TB 20 phiên','✓','a'),('Mình mua bao nhiêu % so với mức đó?','✓','b'),('Chênh lệch giá mua/bán','✓','d')]))+mascot('"Thanh khoản là<br>cửa thoát hiểm.<br>Xem nó trước<br>khi bước vào."',40),
 '<b>Thanh khoản</b> là khả năng mua bán nhanh mà giá không bị đẩy đi quá xa. Mã thanh khoản thấp có thể <b>"nhốt" bạn lại</b> đúng lúc cần thoát.'))
S.append(final(head,foot,'XEM<br><span style="color:'+ORG+'">CỬA THOÁT</span><br>TRƯỚC KHI VÀO','Trước khi mua mã ít giao dịch, F0 nên nhớ:',['Xem khối lượng khớp trung bình 20 phiên','Lượng mua nên nhỏ so với khớp mỗi ngày','Mã ít người mua thì bán ra rất khó','Bán gấp thường phải chấp nhận giá thấp'],ORG,'Gửi cho người bạn mê<br>“mã ít người biết” 🚪'))
EPS['tap17']=S

# ---------- TẬP 18: CỔ PHIẾU THƯỞNG (Mai) ----------
head,foot,pg=ep('CHUYỆN F0 · TẬP 18'); S=[]; SH='#DB2777'
S.append(cover(head,foot,f'ĐƯỢC <span style="color:{GRN}">THƯỞNG</span><br>50% CỔ PHIẾU,<br>TÀI KHOẢN<br><span style="color:{RED}">VẪN 30 TRIỆU</span>',person('f','excited',1.55,SH),app('1.500 cp','+500 cp thưởng',GRN,'Số cổ phiếu đang có')))
S.append(pg(2,left(ttl('Trước ngày chốt quyền')+kv([('Mai có','1.000 cp','a'),('Giá','30.000đ','b'),('Giá trị','30 triệu','d')]))+who('f','excited',SH)+bub('"Được tặng<br>thêm 500 cổ<br>phiếu, sướng!"','right:40px;top:60px',w=300),
 'Công ty của Mai thưởng cổ phiếu <b>tỷ lệ 2:1</b>: có 2 cổ phiếu được thêm 1. Mai có <b>1.000 cổ phiếu</b>, sắp nhận thêm 500. "Tài sản tăng 50%!"'))
S.append(pg(3,left(ttl('Ngày GDKHQ: giá được điều chỉnh')+kv([('Số cổ phiếu','1.000 → 1.500','a'),('Giá tham chiếu','30.000 → 20.000đ','b'),('Giá trị','vẫn 30 triệu','d')]))+who('f','shock',SH),
 'Ngày GDKHQ, giá tham chiếu được <b>điều chỉnh từ 30.000đ xuống 20.000đ</b>. 1.500 × 20.000đ = <b>vẫn 30 triệu</b>. Không thêm, không bớt.'))
S.append(pg(4,f'<div style="position:absolute;left:60px;top:60px;width:520px">{ttl("Cắt bánh thành nhiều miếng hơn")}<svg width="520" height="300" viewBox="0 0 520 300"><circle cx="120" cy="150" r="105" fill="#F9A8D4" stroke="{INK}" stroke-width="6"/><path d="M120 150 L120 45 M120 150 L211 202 M120 150 L29 202" stroke="{INK}" stroke-width="6"/><text x="260" y="160" font-family="Anton" font-size="56" fill="{INK}">=</text><circle cx="400" cy="150" r="105" fill="#F9A8D4" stroke="{INK}" stroke-width="6"/><path d="M400 150 L400 45 M400 150 L491 98 M400 150 L491 202 M400 150 L400 255 M400 150 L309 202 M400 150 L309 98" stroke="{INK}" stroke-width="6"/></svg>{txt("3 miếng hay 6 miếng, vẫn là 1 cái bánh.")}</div>'+who('f','neutral',SH),
 'Cổ phiếu thưởng giống <b>cắt chiếc bánh thành nhiều miếng hơn</b>. Giá trị công ty không đổi, chỉ chia cho nhiều cổ phiếu hơn.'))
S.append(pg(5,left(ttl('Điều thật sự quan trọng:')+kv([('Lợi nhuận có tăng tương xứng?','?','a'),('EPS có bị pha loãng?','?','b'),('Vì sao công ty chia thưởng?','?','d')]))+mascot('"Nhiều cổ phiếu<br>hơn không có<br>nghĩa là<br>giàu hơn."',50),
 'Sau khi chia thưởng, nếu lợi nhuận không tăng tương xứng thì <b>lợi nhuận trên mỗi cổ phiếu (EPS) sẽ giảm</b>. Đó mới là điều F0 cần xem.'))
S.append(final(head,foot,'CỔ PHIẾU THƯỞNG<br><span style="color:'+GRN+'">KHÔNG PHẢI</span><br>TIỀN THƯỞNG','Khi nghe tin “thưởng cổ phiếu”, F0 nên nhớ:',['Ngày GDKHQ giá được điều chỉnh giảm','Tổng giá trị nắm giữ không đổi','Xem EPS sau khi tăng số cổ phiếu','Đừng mua chỉ vì tin “được tặng thêm”'],GRN,'Gửi cho người bạn đang<br>chờ “được tặng cổ phiếu” 🎁'))
EPS['tap18']=S

# ---------- TẬP 19: ĐẶT NHẦM LỆNH (Phúc) ----------
head,foot,pg=ep('CHUYỆN F0 · TẬP 19'); S=[]; SH='#0369A1'
order=lambda q,v,c: f'<div style="width:440px;background:#fff;border:6px solid {INK};border-radius:30px;overflow:hidden"><div style="background:{INK};color:#fff;padding:14px 24px;font-size:22px;font-weight:700">📱 Lệnh mua · đã khớp</div><div style="padding:20px 26px;font-size:28px;font-weight:700;line-height:1.6"><div style="display:flex;justify-content:space-between"><span>Mã</span><span>P</span></div><div style="display:flex;justify-content:space-between"><span>Giá</span><span>50.000đ</span></div><div style="display:flex;justify-content:space-between"><span>Khối lượng</span><span style="color:{c}">{q}</span></div><div style="display:flex;justify-content:space-between;border-top:3px dashed #DDD4C4;margin-top:6px;padding-top:6px"><span>Giá trị</span><span style="color:{c}">{v}</span></div></div></div>'
S.append(cover(head,foot,f'THỪA <span style="color:{RED}">MỘT SỐ 0</span>,<br>TÔI MUA<br>GẤP <span style="color:{RED}">10 LẦN</span><br>DỰ ĐỊNH',person('m','shock',1.55,SH),order('1.000 cp','50 triệu',RED)))
S.append(pg(2,f'<div style="position:absolute;left:60px;top:60px">{order("100 cp","5 triệu",GRN).replace("đã khớp","dự định")}</div>'+who('m','happy',SH)+bub('"Mua thử<br>100 cổ thôi."','right:40px;top:60px',w=280),
 'Phúc định mua thử <b>100 cổ phiếu</b> mã P giá 50.000đ, khoảng <b>5 triệu</b>. Đang họp, Phúc tranh thủ đặt lệnh nhanh trên điện thoại.'))
S.append(pg(3,f'<div style="position:absolute;left:60px;top:60px">{order("1.000 cp","50 triệu",RED)}</div>'+who('m','shock',SH),
 'Lệnh khớp ngay. Phúc nhìn lại: <b>1.000 cổ phiếu, 50 triệu</b>. Thừa một số 0. Tài khoản đủ tiền nên hệ thống <b>không chặn lại</b>.'))
S.append(pg(4,left(ttl('Hôm sau giá giảm 6%')+kv([('Nếu đúng 100 cp','−300.000đ','a'),('Thực tế 1.000 cp','−3 triệu','d')])+txt('Cùng một biến động, khoản lỗ gấp 10 lần.'))+who('m','sad',SH),
 'Hôm sau giá giảm <b>6%</b>. Đáng lẽ chỉ lỗ 300.000đ, Phúc lỗ <b>3 triệu</b>. Bán bớt thì mất thêm phí, giữ thì <b>một mã chiếm gần hết tài khoản</b>.'))
S.append(pg(5,left(ttl('Trước khi bấm “Xác nhận”:')+kv([('Đúng mã, đúng giá?','✓','a'),('Khối lượng: đếm số 0','✓','b'),('Giá trị lệnh có hợp lý?','✓','d')]))+mascot('"Chậm 5 giây<br>đọc lại lệnh,<br>đỡ 5 tuần<br>tiếc nuối."',50),
 'Phần lớn lỗi đặt lệnh xảy ra khi <b>vội</b>: đang họp, đang lái xe, đang hồi hộp. Lệnh đã khớp thì <b>không hủy được</b>.'))
S.append(final(head,foot,'ĐỌC LẠI<br>LỆNH <span style="color:'+BLUE+'">TRƯỚC</span><br>KHI BẤM','Mỗi lần đặt lệnh, F0 nên nhớ:',['Kiểm tra mã, giá, khối lượng, giá trị lệnh','Không đặt lệnh khi đang vội hoặc mất tập trung','Tắt chế độ đặt lệnh nhanh nếu hay nhầm','Lệnh đã khớp thì không hủy được'],BLUE,'Gửi cho người bạn hay<br>“đặt lệnh trong giờ họp” 📱'))
EPS['tap19']=S

# ---------- TẬP 20: DỒN 1 NGÀNH (Đức) ----------
head,foot,pg=ep('CHUYỆN F0 · TẬP 20'); S=[]; SH='#4D7C0F'
S.append(cover(head,foot,f'TÔI CÓ <span style="color:{GRN}">3 MÃ</span>,<br>NHƯNG THẬT<br>RA CHỈ LÀ<br><span style="color:{RED}">1 CANH BẠC</span>',person('m','shock',1.55,SH),app('180 triệu','−40%',RED)))
S.append(pg(2,left(ttl('Danh mục 300 triệu của Đức')+kv([('Mã D1 · ngành K','100 triệu','a'),('Mã D2 · ngành K','100 triệu','b'),('Mã D3 · ngành K','100 triệu','d')]))+who('m','happy',SH)+bub('"Chia 3 mã<br>là đa dạng<br>rồi nhé!"','right:40px;top:60px',w=290),
 'Đức chia 300 triệu vào <b>3 mã</b>, mỗi mã 100 triệu. "Không bỏ hết trứng vào một giỏ." Nhưng cả 3 công ty đều <b>cùng một ngành</b>.'))
S.append(pg(3,f'<div style="position:absolute;left:60px;top:60px">{news("Ngành K gặp khó: chi phí tăng, đơn hàng giảm","📰 TIN NGÀNH")}</div>'+who('m','shock',SH),
 'Rồi ngành K gặp khó: chi phí tăng, đơn hàng giảm. Tin xấu của ngành <b>ảnh hưởng cùng lúc</b> đến cả 3 công ty Đức đang giữ.'))
S.append(pg(4,left(ttl('Sau 4 tháng')+bars([(('D1','−35%'),65,RED),(('D2','−40%'),60,RED),(('D3','−45%'),55,RED)],230)+txt('Tài khoản: 300 → 180 triệu (−40%)'))+who('m','sad',SH),
 'Cả 3 mã cùng giảm <b>35–45%</b>. Tài khoản còn <b>180 triệu</b>. Ba mã cùng ngành thường <b>tăng giảm cùng nhau</b>, nên gần như chỉ là một khoản đầu tư.'))
S.append(pg(5,left(ttl('Đa dạng hóa thật sự là:')+kv([('Nhiều ngành khác nhau','✓','a'),('Không để 1 mã quá lớn','✓','b'),('Giữ một phần tiền mặt','✓','d')]))+mascot('"3 quả trứng<br>trong 3 giỏ đặt<br>chung 1 xe vẫn<br>vỡ cùng nhau."',40),
 'Đa dạng hóa không phải là <b>nhiều mã</b>, mà là các khoản đầu tư <b>không cùng chịu một rủi ro</b>. Khác ngành, khác yếu tố tác động.'))
S.append(final(head,foot,'NHIỀU MÃ<br><span style="color:'+ORG+'">CHƯA CHẮC</span><br>ĐÃ ĐA DẠNG','Khi chia danh mục, F0 nên nhớ:',['Mã cùng ngành thường tăng giảm cùng nhau','Chia vốn qua nhiều ngành khác nhau','Đặt giới hạn tỷ trọng cho mỗi ngành, mỗi mã','Xem lại danh mục khi một ngành quá lớn'],ORG,'Gửi cho người bạn có<br>“3 mã cùng một ngành” 🧺'))
EPS['tap20']=S

# ---------- TẬP 21: "TIN NỘI BỘ" (Thảo) ----------
head,foot,pg=ep('CHUYỆN F0 · TẬP 21'); S=[]; SH='#C2410C'
S.append(cover(head,foot,f'ANH HỌ BẢO<br>CÓ “<span style="color:{RED}">TIN NỘI BỘ</span>”,<br>TÔI MUA VÀ<br><span style="color:{RED}">KẸT −25%</span>',person('f','shock',1.55,SH),news('“Tuần sau công ty ký hợp đồng lớn, mua đi!”','💬 Tin nhắn · Anh họ')))
S.append(pg(2,f'<div style="position:absolute;left:40px;top:40px">{chat([("","Em ơi, công ty T tuần sau ký hợp đồng lớn, người trong công ty nói anh đấy","admin"),("","Mua ngay đi, công bố là tăng mạnh","admin"),("","Thật hả anh? Em mua luôn 🙏","me")],title="Anh họ",sub="đang hoạt động").replace("Thầy Đầu Tư ✅","Anh họ").replace(chr(39)+"phone"+chr(39),chr(39)+"phone"+chr(39)).replace("class=\"phone\"","class=\"phone\" style=\"width:560px;height:480px\"")}</div>'+who('f','excited',SH),
 'Anh họ nhắn: "Công ty T <b>tuần sau ký hợp đồng lớn</b>, người trong công ty nói đấy." Thảo tin ngay và mua <b>150 triệu</b> cổ phiếu T.'))
S.append(pg(3,left(line('10,120 120,90 200,110 300,170 400,220 490,260',dot(120,90,ORG,'Thảo mua',60)+dot(490,260,RED,'−25%',230)),60,520)+who('f','sad',SH),
 'Một tuần, rồi một tháng trôi qua. Không có hợp đồng nào được công bố. Giá cổ phiếu T <b>giảm 25%</b>. 150 triệu còn <b>112,5 triệu</b>.'))
S.append(pg(4,left(ttl('“Tin nội bộ” truyền miệng thường:')+kv([('Đã cũ: người khác mua trước rồi','✗','a'),('Sai lệch qua nhiều người kể','✗','b'),('Không kiểm chứng được','✗','d')]))+who('f','neutral',SH),
 'Tin đến tai Thảo đã qua <b>nhiều người kể lại</b>. Có khi sai, có khi đã cũ, có khi được tung ra để <b>có người mua cho người khác bán</b>.'))
S.append(pg(5,left(ttl('Điều F0 cần biết:')+kv([('Giao dịch dựa trên thông tin nội bộ là hành vi bị pháp luật cấm','⚠','d'),('Chỉ dùng thông tin công bố chính thức','✓','a')]))+mascot('"Nếu tin chỉ<br>truyền miệng,<br>hãy coi như<br>chưa có tin."',50),
 'Nếu là tin nội bộ thật, <b>dùng nó để mua bán là vi phạm pháp luật</b>. Còn nếu không thật, đó là tin đồn. <b>Cả hai đều không nên dùng.</b>'))
S.append(final(head,foot,'TIN NỘI BỘ<br><span style="color:'+RED+'">KHÔNG PHẢI</span><br>LỐI TẮT','Khi nghe “tin nội bộ”, F0 nên nhớ:',['Tin truyền miệng thường đã cũ hoặc sai','Dùng thông tin nội bộ để giao dịch là phạm luật','Kiểm tra trên trang công bố thông tin chính thức','Không mua chỉ vì “người trong công ty nói”'],RED,'Gửi cho người bạn hay<br>có “tin nội bộ” 🤫'))
EPS['tap21']=S

# ---------- TẬP 22: LÃI MÀ KHÔNG CÓ TIỀN (Quân) ----------
head,foot,pg=ep('CHUYỆN F0 · TẬP 22'); S=[]; SH='#1E40AF'
S.append(cover(head,foot,f'CÔNG TY<br><span style="color:{GRN}">LÃI TO</span>, NHƯNG<br><span style="color:{RED}">KHÔNG CÓ</span><br><span style="color:{RED}">TIỀN</span> THẬT',person('m','shock',1.55,SH),card('📄 Báo cáo công ty Q','Lãi +60%','Dòng tiền KD: âm',RED)))
S.append(pg(2,f'<div style="position:absolute;left:60px;top:60px">{news("Công ty Q: lợi nhuận năm tăng 60%","📰 KẾT QUẢ KINH DOANH")}</div>'+who('m','excited',SH)+bub('"Lãi tăng<br>60%, mua<br>thôi!"','right:40px;top:60px',w=280),
 'Quân thấy công ty Q báo <b>lợi nhuận tăng 60%</b>. Quân chỉ đọc dòng lợi nhuận rồi mua. Phần dòng tiền ở cuối báo cáo, Quân bỏ qua.'))
S.append(pg(3,left(ttl('Báo cáo của công ty Q')+kv([('Lợi nhuận sau thuế','+100 tỷ','b'),('Khoản phải thu (khách nợ)','+300 tỷ','a'),('Dòng tiền từ kinh doanh','−150 tỷ','d')]))+who('m','neutral',SH),
 'Công ty bán được hàng, ghi nhận lãi, nhưng <b>khách hàng chưa trả tiền</b>. Khoản phải thu tăng 300 tỷ, dòng tiền kinh doanh <b>âm 150 tỷ</b>.'))
S.append(pg(4,left(line('10,90 120,70 220,100 320,170 420,230 500,260',dot(120,70,ORG,'Quân mua',40)+dot(500,260,RED,'−35%',230)),60,520)+who('m','sad',SH),
 'Để có tiền hoạt động, công ty phải <b>vay thêm</b>. Rồi một số khách hàng chậm trả, công ty phải trích lập dự phòng. Giá cổ phiếu <b>giảm 35%</b>.'))
S.append(pg(5,left(ttl('Ngoài lợi nhuận, xem thêm:')+kv([('Lưu chuyển tiền thuần từ HĐKD','✓','a'),('Khoản phải thu tăng nhanh?','✓','b'),('Nợ vay tăng để bù tiền?','✓','d')]))+mascot('"Lợi nhuận là<br>ý kiến. Tiền<br>mặt là sự thật."',60),
 'Lợi nhuận trên giấy cần đi kèm <b>tiền thật chảy về</b>. Lãi liên tục mà dòng tiền kinh doanh âm nhiều kỳ là <b>dấu hiệu cần xem kỹ</b>.'))
S.append(final(head,foot,'LÃI<br><span style="color:'+BLUE+'">PHẢI ĐI KÈM</span><br>TIỀN','Khi đọc báo cáo tài chính, F0 nên nhớ:',['Xem dòng tiền từ hoạt động kinh doanh','Phải thu tăng nhanh hơn doanh thu: cẩn thận','Lãi mà phải vay thêm để hoạt động: hỏi vì sao','Đọc cả báo cáo, không chỉ dòng lợi nhuận'],BLUE,'Gửi cho người bạn chỉ<br>đọc “dòng lợi nhuận” 📄'))
EPS['tap22']=S

# ---------- TẬP 23: GIAO TÀI KHOẢN CHO "CHUYÊN GIA" (Hằng) ----------
head,foot,pg=ep('CHUYỆN F0 · TẬP 23'); S=[]; SH='#BE185D'
S.append(cover(head,foot,f'GIAO TÀI<br>KHOẢN CHO<br>“<span style="color:{PUR}">CHUYÊN GIA</span>”,<br>3 THÁNG <span style="color:{RED}">−70%</span>',person('f','shock',1.55,SH,'#3F2A1E'),app('60 triệu','−70%',RED)))
S.append(pg(2,f'<div style="position:absolute;left:40px;top:40px">{chat([("","Chị gửi em tài khoản, mật khẩu với mã OTP, em quản lý hộ","admin"),("","Lãi chia đôi 50/50, lỗ em không lấy phí đâu ạ","admin"),("","Ok em, chị bận quá, nhờ em nhé","me")],title="Chuyên gia chứng khoán",sub="5.000 người theo dõi").replace("Thầy Đầu Tư ✅","Chuyên gia").replace("class=\"phone\"","class=\"phone\" style=\"width:560px;height:480px\"")}</div>'+who('f','happy',SH,'#3F2A1E'),
 'Hằng bận, không có thời gian theo dõi. Một "chuyên gia" trên mạng đề nghị <b>quản lý hộ tài khoản 200 triệu</b>, lãi chia đôi. Hằng gửi mật khẩu và OTP.'))
S.append(pg(3,left(ttl('Sau 3 tháng')+kv([('Số lệnh đã đặt','120 lệnh','a'),('Dùng margin','Có','b'),('Tài khoản còn','60 triệu','d')]))+who('f','shock',SH,'#3F2A1E'),
 'Ba tháng sau, tài khoản có <b>120 lệnh</b> mua bán, có cả lệnh vay margin Hằng không hề biết. 200 triệu còn <b>60 triệu</b>.'))
S.append(pg(4,left(ttl('Thỏa thuận “lãi chia đôi”')+kv([('Khi lãi','Người kia hưởng 50%','a'),('Khi lỗ','Hằng chịu 100%','d')])+txt('Người quản lý hộ không mất gì khi đánh liều.'))+who('f','sad',SH,'#3F2A1E'),
 'Cách chia "lãi chia đôi, lỗ mình chịu" khiến người quản lý hộ <b>đánh càng liều càng có lợi</b>. Không có hợp đồng, Hằng <b>không biết đòi ai</b>.'))
S.append(pg(5,left(ttl('Nếu muốn nhờ người quản lý tiền:')+kv([('Chỉ chọn tổ chức được cấp phép','✓','a'),('Có hợp đồng rõ ràng','✓','b'),('Không đưa mật khẩu, OTP cho ai','✓','d')]))+mascot('"Mật khẩu và OTP<br>là chìa khóa két<br>sắt. Không đưa<br>cho người lạ."',40),
 'Quản lý tiền cho người khác cần <b>giấy phép và hợp đồng</b>. Đưa mật khẩu cho cá nhân trên mạng là <b>giao toàn quyền tài sản</b> cho người mình không biết.'))
S.append(final(head,foot,'KHÔNG GIAO<br><span style="color:'+PUR+'">MẬT KHẨU</span><br>CHO AI','Trước khi nhờ người “quản lý hộ”, F0 nên nhớ:',['Không đưa mật khẩu, mã OTP cho bất kỳ ai','Chỉ ủy thác cho tổ chức được cấp phép','Phải có hợp đồng, báo cáo định kỳ','“Lãi chia đôi, lỗ mình chịu” là bất lợi cho bạn'],PUR,'Gửi cho người bạn đang<br>định “nhờ người chơi hộ” 🔐'))
EPS['tap23']=S

# ---------- TẬP 24: MUA KHÔNG CÓ KẾ HOẠCH (Vy) ----------
head,foot,pg=ep('CHUYỆN F0 · TẬP 24'); S=[]; SH='#6D28D9'
S.append(cover(head,foot,f'LÃI <span style="color:{GRN}">15%</span> KHÔNG<br>BÁN, ĐẾN <span style="color:{RED}">−10%</span><br>THÌ HOẢNG<br>LOẠN <span style="color:{RED}">BÁN</span>',person('f','shock',1.55,SH),app('−10%','từng +15%',RED,'Lãi/lỗ mã V')))
S.append(pg(2,left(ttl('Vy mua mã V')+kv([('Lý do mua','"Thấy nhiều người nói"','a'),('Khi nào bán?','Chưa nghĩ','b'),('Lỗ bao nhiêu thì dừng?','Chưa nghĩ','d')]))+who('f','happy',SH)+bub('"Cứ mua đã,<br>tính sau!"','right:40px;top:60px',w=280),
 'Vy mua mã V vì <b>thấy nhiều người nhắc</b>. Bán khi nào, lỗ bao nhiêu thì dừng, Vy <b>chưa nghĩ tới</b>. "Cứ mua đã, tính sau."'))
S.append(pg(3,left(line('10,240 120,170 220,90 300,110 390,200 490,300',dot(220,90,GRN,'+15%',60)+dot(490,300,RED,'−10%',270)),60,520)+who('f','neutral',SH),
 'Giá tăng <b>15%</b>, Vy nghĩ "chờ thêm". Rồi giá quay đầu, về hòa vốn, Vy nghĩ "chờ lên lại". Đến <b>−10%</b>, Vy hoảng và bán hết.'))
S.append(pg(4,left(ttl('Mỗi quyết định đều đến từ cảm xúc')+kv([('+15%','Tham: chờ thêm','b'),('0%','Hy vọng: chờ lên lại','a'),('−10%','Sợ: bán tháo','d')]))+who('f','sad',SH),
 'Không có kế hoạch, mỗi lúc giá thay đổi Vy lại <b>quyết định theo cảm xúc</b>: tham khi lãi, hy vọng khi hòa, sợ khi lỗ.'))
S.append(pg(5,left(ttl('Kế hoạch 4 dòng trước khi mua:')+kv([('1. Vì sao mua?','✍','a'),('2. Giữ bao lâu, khi nào xem lại?','✍','b'),('3. Lỗ bao nhiêu thì dừng?','✍','a'),('4. Bỏ vào bao nhiêu % vốn?','✍','d')]))+mascot('"Viết kế hoạch<br>khi bình tĩnh,<br>làm theo khi<br>hồi hộp."',50),
 'Kế hoạch không cần phức tạp. Chỉ cần <b>viết ra trước khi mua</b>, lúc còn bình tĩnh. Khi giá biến động, bạn đã biết mình sẽ làm gì.'))
S.append(final(head,foot,'MUA<br><span style="color:'+PUR+'">CÓ KẾ HOẠCH</span><br>BÁN CÓ LÝ DO','Trước mỗi lệnh mua, F0 nên nhớ:',['Viết lý do mua bằng một câu','Đặt trước mức lỗ tối đa chấp nhận được','Xác định tỷ trọng vốn cho mã này','Lý do mua sai thì bán, dù đang lãi hay lỗ'],PUR,'Gửi cho người bạn hay<br>“cứ mua đã, tính sau” 📝'))
EPS['tap24']=S

# ---------- TẬP 25: CHỜ "ĐÚNG ĐÁY" (Khánh) ----------
head,foot,pg=ep('CHUYỆN F0 · TẬP 25'); S=[]; SH='#0F766E'
S.append(cover(head,foot,f'CHỜ “<span style="color:{GRN}">ĐÚNG ĐÁY</span>”<br>SUỐT 2 NĂM,<br>TÔI <span style="color:{RED}">CHƯA MUA</span><br>CỔ NÀO',person('m','neutral',1.55,SH),app('100 triệu','0 cổ phiếu',ORG,'Tiền chờ đầu tư')))
S.append(pg(2,left(ttl('Khánh có 100 triệu để đầu tư dài hạn')+kv([('Giá giảm','"Chờ giảm thêm"','a'),('Giá tăng','"Chờ điều chỉnh"','b'),('Sau 2 năm','Vẫn chưa mua','d')]))+who('m','neutral',SH)+bub('"Mua lúc<br>nào cho<br>đúng đáy?"','right:40px;top:60px',w=280),
 'Khánh để dành <b>100 triệu</b> để đầu tư dài hạn. Giá giảm thì chờ giảm thêm, giá tăng thì chờ điều chỉnh. <b>Hai năm</b> trôi qua, Khánh chưa mua lần nào.'))
S.append(pg(3,left(ttl('Cách khác: chia 4 lần, mỗi tháng 25 triệu')+kv([('Tháng 1 · 20.000đ','1.250 cp','a'),('Tháng 2 · 16.000đ','1.562 cp','b'),('Tháng 3 · 18.000đ','1.389 cp','a'),('Tháng 4 · 22.000đ','1.136 cp','d')]))+mascot('"Không cần<br>đoán đáy."',60),
 'Một cách khác là <b>chia nhỏ và mua định kỳ</b>: mỗi tháng 25 triệu, không cần đoán giá. Tháng giá thấp mua được nhiều, tháng giá cao mua được ít.'))
S.append(pg(4,left(ttl('Kết quả sau 4 tháng (ví dụ minh họa)')+kv([('Tổng số cổ phiếu','5.337 cp','a'),('Giá vốn trung bình','≈ 18.700đ','b'),('Trung bình 4 mức giá','19.000đ','d')])+txt('Giá vốn thấp hơn trung bình giá, vì mua nhiều hơn khi giá thấp.'))+who('m','happy',SH),
 'Giá vốn trung bình <b>khoảng 18.700đ</b>, thấp hơn trung bình 4 mức giá. Không cần mua đúng đáy, Khánh vẫn có <b>giá vốn hợp lý</b>.'))
S.append(pg(5,left(ttl('Mua định kỳ khác “bình quân giá xuống”:')+kv([('Có lịch cố định từ trước','✓','a'),('Số tiền mỗi lần bằng nhau','✓','b'),('Vẫn cần chọn tài sản tốt','!','d')]))+mascot('"Kỷ luật đều đặn<br>dễ hơn đoán<br>đúng thời điểm."',60),
 'Mua định kỳ <b>không đảm bảo có lãi</b> và vẫn cần chọn đúng tài sản. Nhưng nó giúp bạn <b>bắt đầu</b>, thay vì chờ một thời điểm hoàn hảo.'))
S.append(final(head,foot,'ĐỪNG CHỜ<br><span style="color:'+GRN+'">THỜI ĐIỂM</span><br>HOÀN HẢO','Với tiền đầu tư dài hạn, F0 nên nhớ:',['Không ai đoán đúng đáy mọi lần','Chia nhỏ tiền, mua theo lịch cố định','Chỉ dùng tiền không cần đến trong 3–5 năm','Mua định kỳ không đảm bảo lãi, cần chọn kỹ'],GRN,'Gửi cho người bạn vẫn<br>đang “chờ đúng đáy” ⏳'))
EPS['tap25']=S

# ---------- TẬP 26: NHẬT KÝ GIAO DỊCH (Tùng) ----------
head,foot,pg=ep('CHUYỆN F0 · TẬP 26'); S=[]; SH='#B91C1C'
S.append(cover(head,foot,f'TÔI GHI LẠI<br><span style="color:{PUR}">30 LỆNH</span>, VÀ<br>THẤY MÌNH<br><span style="color:{RED}">SAI Ở ĐÂU</span>',person('m','excited',1.55,SH),card('📒 Nhật ký 3 tháng','30 lệnh','12 lãi · 18 lỗ',PUR)))
S.append(pg(2,left(ttl('Tùng sau 3 tháng giao dịch')+kv([('Tổng số lệnh','30','a'),('Lệnh lãi','12','b'),('Lệnh lỗ','18','d')]))+who('m','sad',SH)+bub('"Lỗ hoài mà<br>không biết<br>vì sao."','right:40px;top:60px',w=290),
 'Tùng lỗ nhiều hơn lãi nhưng <b>không biết vì sao</b>. Tùng quyết định ghi lại từng lệnh: mua vì sao, bán vì sao, kết quả ra sao.'))
S.append(pg(3,left(ttl('Mỗi lệnh, Tùng ghi 4 cột')+kv([('Ngày · mã · giá','📅','a'),('Lý do mua','💭','b'),('Lý do bán','🚪','a'),('Kết quả và bài học','✍','d')]))+who('m','neutral',SH),
 'Mỗi dòng nhật ký chỉ mất <b>2 phút</b>: ngày, mã, giá, lý do mua, lý do bán, kết quả. Sau 3 tháng, Tùng có <b>30 dòng</b> để nhìn lại.'))
S.append(pg(4,left(ttl('Nhóm lại theo lý do mua')+kv([('Theo tin, theo nhóm: 12 lệnh','10 lỗ','d'),('Có kế hoạch: 10 lệnh','7 lãi','b'),('Mua theo cảm giác: 8 lệnh','5 lỗ','a')]))+who('m','shock',SH),
 'Nhìn lại, Tùng thấy <b>10/12 lệnh mua theo tin</b> bị lỗ, còn <b>7/10 lệnh có kế hoạch</b> có lãi. Vấn đề không nằm ở thị trường, mà ở <b>cách Tùng ra quyết định</b>.'))
S.append(pg(5,left(ttl('Tùng thay đổi:')+kv([('Bỏ mua theo tin nhóm','✓','a'),('Mỗi lệnh có kế hoạch 4 dòng','✓','b'),('Cuối tháng đọc lại nhật ký','✓','d')]))+mascot('"Không ghi lại,<br>bạn sẽ lặp lại."',60),
 'Nhật ký không làm bạn thắng mọi lệnh. Nó giúp bạn <b>thấy rõ thói quen của chính mình</b>, để bớt lặp lại những lỗi cũ.'))
S.append(final(head,foot,'GHI LẠI<br>ĐỂ <span style="color:'+PUR+'">KHÔNG</span><br>LẶP LẠI','Bắt đầu nhật ký giao dịch, F0 nên nhớ:',['Ghi ngày, mã, giá, lý do mua và bán','Ghi cả cảm xúc lúc đặt lệnh','Cuối tháng nhóm lệnh theo lý do để so sánh','Sửa thói quen, không chỉ sửa từng lệnh'],PUR,'Gửi cho người bạn muốn<br>giao dịch có kỷ luật 📒'))
EPS['tap26']=S

async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--no-sandbox'])
        g=await b.new_page(viewport={'width':1080,'height':1350})
        for name,S in EPS.items():
            if ONLY and name not in ONLY: continue
            n=name[3:]; d=os.path.join(OUT,f'tap{n}'); os.makedirs(d,exist_ok=True)
            for i,h in enumerate(S,1):
                fn=f'/tmp/{name}_{i}.html'; open(fn,'w').write(h)
                await g.goto('file://'+fn); await g.wait_for_timeout(250)
                await g.screenshot(path=os.path.join(d,f'tap{n}_{i}.png'))
        await b.close()
if __name__=='__main__' or True:
    asyncio.run(main())
