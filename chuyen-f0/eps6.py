# Chuyện F0 tập 41–47 (Claude tự soạn 30/12/2026 theo OPS.md §5.5, Sally cho phép không cần duyệt từ 17/12).
# Dựng ảnh: python3 chuyen-f0/eps6.py chuyen-f0 [tap41,tap42]   (chuẩn bị như OPS.md §5.5 mục 3)
import os
HERE6=os.path.dirname(os.path.abspath(__file__))
_s=open(os.path.join(HERE6,'eps3.py')).read()
_pre,_rest=_s.split('\n# ---------- TẬP 13',1)
_main='async def main():'+_rest.split('async def main():',1)[1]
__file__=os.path.join(HERE6,'eps3.py'); exec(_pre)
def r(t): return f'<span style="color:{RED}">{t}</span>'
def g_(t): return f'<span style="color:{GRN}">{t}</span>'
def p_(t): return f'<span style="color:{PUR}">{t}</span>'
H='#3F2A1E'
def big(t,c,fs=110): return f'<div style="margin-top:26px;font-family:Anton;font-size:{fs}px;color:{c};line-height:1.1">{t}</div>'

# ---------- TẬP 41: THẮNG 5 LỆNH LIỀN (Kiên) ----------
head,foot,pg=ep('CHUYỆN F0 · TẬP 41'); S=[]; SH='#0E7490'
S.append(cover(head,foot,f'THẮNG {g_("5 LỆNH")}<br>LIỀN, TÔI TƯỞNG<br>MÌNH LÀ {r("THIÊN TÀI")}',person('m','cool',1.55,SH),card('🏆 Thành tích của Kiên','5/5 lệnh thắng','Lệnh thứ 6: −27,5 triệu',RED)))
S.append(pg(2,left(ttl('Bảng thành tích của Kiên')+kv([('Số lệnh','5 lệnh','a'),('Mỗi lệnh 20 triệu','+10%','b'),('Tổng lãi','+10 triệu','d')])+txt('Tài khoản 100 triệu thành 110 triệu.'))+who('m','excited',SH)+bub('"Chọn mã<br>nào cũng<br>trúng!"','right:40px;top:60px',w=290),
 'Kiên có <b>100 triệu</b>. Năm lệnh đầu, mỗi lệnh <b>20 triệu</b>, lệnh nào cũng lãi khoảng <b>10%</b>. Tài khoản lên <b>110 triệu</b>.'))
S.append(pg(3,left(ttl('Cùng thời gian đó')+kv([('Thị trường chung','đang tăng','a'),('Phần lớn các mã','đều tăng','b'),('Bạn bè của Kiên','cũng lãi','d')])+txt('Lãi nhờ mình hay nhờ con sóng?'))+who('m','neutral',SH),
 'Kiên không để ý: lúc đó <b>cả thị trường đang tăng</b>, hầu hết các mã đều lên. <b>5 lệnh</b> cũng là quá ít để biết mình giỏi hay chỉ gặp thời.'))
S.append(pg(4,left(ttl('Lệnh thứ 6: dồn hết')+kv([('Kiên mua 1 mã','110 triệu','a'),('Mã đó giảm','−25%','b'),('Tài khoản còn','82,5 triệu','d')])+big('−27,5 TR',RED,96)+txt('Một lệnh xóa sạch 5 lệnh thắng.'))+who('m','sad',SH),
 'Tự tin, Kiên dồn <b>cả 110 triệu</b> vào một mã. Mã giảm <b>25%</b>, Kiên mất <b>27,5 triệu</b>. So với vốn ban đầu, tài khoản <b>âm 17,5%</b>.'))
S.append(pg(5,left(ttl('Trước khi tăng tiền, tự hỏi:')+kv([('Mình lãi hơn thị trường không?','?','a'),('5 lệnh đã đủ để kết luận?','?','b'),('Thua 1 lệnh có mất hết lãi?','?','d')]))+mascot('"Thắng khi cả<br>chợ cùng thắng<br>chưa phải tài."',50),
 'Đang thắng là lúc dễ <b>tăng tiền mỗi lệnh</b> nhất. Hãy so kết quả với <b>thị trường chung</b> và giữ quy mô lệnh như kế hoạch.'))
S.append(final(head,foot,f'THẮNG VÌ<br>{p_("TÀI")} HAY<br>VÌ {r("SÓNG")}?','Khi đang thắng liên tiếp, F0 nên nhớ:',['So lãi của mình với thị trường chung','Vài lệnh thắng chưa đủ để kết luận','Giữ quy mô lệnh như kế hoạch','Không để một lệnh xóa sạch thành quả'],PUR,'Gửi cho người bạn đang<br>"thắng mãi không thua" 🏆'))
EPS['tap41']=S

# ---------- TẬP 42: P/E THẤP Ở ĐỈNH CHU KỲ (Hạnh) ----------
head,foot,pg=ep('CHUYỆN F0 · TẬP 42'); S=[]; SH='#BE185D'
S.append(cover(head,foot,f'P/E {g_("CHỈ 4")}, RẺ<br>NHẤT NGÀNH, SAO<br>VẪN {r("GIẢM 40%")}?',person('f','shock',1.55,SH,H),card('🏭 Công ty thép T','P/E 4 → 12','Giá giảm, P/E lại tăng',RED)))
S.append(pg(2,left(ttl('Hạnh thấy công ty T')+kv([('Giá cổ phiếu','20.000đ','a'),('Lãi mỗi cổ phiếu (EPS)','5.000đ','b'),('P/E','4 lần','d')]))+who('f','happy',SH,H)+bub('"P/E 4,<br>rẻ thế này<br>còn chờ gì!"','right:40px;top:60px',w=290),
 'Công ty T làm thép, năm nay <b>giá thép đang cao</b>, mỗi cổ phiếu lãi <b>5.000đ</b>. Hạnh mua <b>3.000 cổ phiếu</b> giá 20.000đ, hết <b>60 triệu</b>.'))
S.append(pg(3,left(ttl('Năm sau, giá thép giảm')+kv([('EPS năm trước','5.000đ','a'),('EPS năm nay','1.000đ','b'),('Lợi nhuận giảm','−80%','d')])+txt('Lãi đi theo giá sản phẩm, lên rồi xuống.'))+who('f','neutral',SH,H),
 'Thép là ngành <b>có chu kỳ</b>: giá bán lên thì lãi tăng vọt, giá bán xuống thì lãi giảm mạnh. Năm sau, EPS của T chỉ còn <b>1.000đ</b>.'))
S.append(pg(4,left(ttl('Cổ phiếu của Hạnh')+kv([('Giá mới','12.000đ','a'),('P/E mới: 12.000 ÷ 1.000','12 lần','b'),('60 triệu còn','36 triệu','d')])+big('−40%',RED,96)+txt('Giá giảm mà P/E tăng gấp 3.'))+who('f','sad',SH,H),
 'Giá về <b>12.000đ</b>, Hạnh mất <b>24 triệu</b>. Lạ là P/E lại <b>tăng từ 4 lên 12</b>, vì lợi nhuận giảm nhanh hơn giá.'))
S.append(pg(5,left(ttl('Với ngành có chu kỳ, xem thêm:')+kv([('Lãi đang ở đỉnh hay đáy?','?','a'),('Giá sản phẩm đang ra sao?','?','b'),('Lợi nhuận 5–10 năm qua','?','d')]))+mascot('"P/E thấp nhất<br>có khi lại là<br>lúc lãi cao nhất."',50),
 'Với thép, phân bón, vận tải biển..., <b>P/E rất thấp thường xuất hiện khi lãi đang ở đỉnh</b>. Hãy nhìn lợi nhuận qua <b>cả chu kỳ</b>, không chỉ một năm.'))
S.append(final(head,foot,f'P/E THẤP<br>{r("CHƯA CHẮC")}<br>LÀ RẺ','Khi mua cổ phiếu ngành có chu kỳ, F0 nên nhớ:',['P/E tính trên lãi của năm vừa qua','Lãi ngành chu kỳ lên xuống rất mạnh','P/E thấp có thể là lúc lãi ở đỉnh','Xem lợi nhuận qua nhiều năm'],RED,'Gửi cho người bạn mê<br>"P/E rẻ nhất ngành" 🏭'))
EPS['tap42']=S

# ---------- TẬP 43: PHÁT HÀNH THÊM, EPS GIẢM (Phong) ----------
head,foot,pg=ep('CHUYỆN F0 · TẬP 43'); S=[]; SH='#334155'
S.append(cover(head,foot,f'LÃI {g_("TĂNG 20%")}, SAO<br>LÃI MỖI CỔ PHIẾU<br>{r("GIẢM 40%")}?',person('m','shock',1.55,SH),card('🍰 Công ty P','×2 cổ phiếu','Bánh to, miếng nhỏ',RED)))
S.append(pg(2,left(ttl('📰 Công ty P báo lãi')+kv([('Năm 1','100 tỷ','a'),('Năm 2','120 tỷ','b'),('Tăng trưởng','+20%','d')]))+who('m','happy',SH)+bub('"Lãi tăng<br>đều, giữ<br>chắc tay!"','right:40px;top:60px',w=290),
 'Phong giữ <b>10.000 cổ phiếu</b> công ty P. Năm 2, P báo lợi nhuận <b>120 tỷ</b>, tăng <b>20%</b>. Phong yên tâm, không đọc thêm.'))
S.append(pg(3,left(ttl('Số cổ phiếu của công ty P')+kv([('Năm 1','100 triệu cp','a'),('Phát hành thêm','+100 triệu cp','b'),('Năm 2','200 triệu cp','d')])+txt('Lợi nhuận phải chia cho gấp đôi số cổ phiếu.'))+who('m','neutral',SH),
 'Trong năm, P <b>phát hành thêm 100 triệu cổ phiếu</b> cho nhà đầu tư khác để huy động vốn. Phong không mua thêm.'))
S.append(pg(4,left(ttl('Lãi trên mỗi cổ phiếu (EPS)')+kv([('Năm 1: 100 tỷ ÷ 100 triệu','1.000đ','a'),('Năm 2: 120 tỷ ÷ 200 triệu','600đ','b'),('Lãi của 10.000 cp','10 → 6 tr','d')])+big('−40%',RED,96)+txt('Lãi tổng tăng, phần của Phong giảm.'))+who('m','sad',SH),
 'Lợi nhuận tổng tăng 20%, nhưng <b>EPS giảm 40%</b>, từ 1.000đ còn <b>600đ</b>. Phần lãi ứng với cổ phiếu của Phong từ <b>10 triệu còn 6 triệu</b>.'))
S.append(pg(5,left(ttl('Lãi tổng tăng? Xem thêm:')+kv([('EPS tăng hay giảm?','?','a'),('Số cổ phiếu tăng bao nhiêu?','?','b'),('Tiền mới làm ra bao nhiêu lãi?','?','d')]))+mascot('"Bánh to hơn,<br>nhưng miếng<br>của mình<br>nhỏ đi."',50),
 'Phát hành thêm không xấu nếu tiền mới tạo ra <b>đủ lợi nhuận</b>. Nhưng cổ đông nhận phần lãi theo <b>mỗi cổ phiếu</b>, nên hãy nhìn EPS.'))
S.append(final(head,foot,f'XEM LÃI<br>{p_("TRÊN MỖI")}<br>CỔ PHIẾU','Khi đọc tin lợi nhuận tăng, F0 nên nhớ:',['Lợi nhuận tổng chưa đủ, hãy xem EPS','Theo dõi số cổ phiếu đang lưu hành','Phát hành thêm làm phần sở hữu nhỏ lại','Hỏi tiền huy động tạo ra lãi bao nhiêu'],PUR,'Gửi cho người bạn chỉ<br>nhìn lợi nhuận tổng 🍰'))
EPS['tap43']=S

# ---------- TẬP 44: SƯU TẦM 25 MÃ (Thảo) ----------
head,foot,pg=ep('CHUYỆN F0 · TẬP 44'); S=[]; SH='#4D7C0F'
S.append(cover(head,foot,f'TÔI GIỮ {r("25 MÃ")},<br>KHÔNG NHỚ NỔI<br>{p_("VÌ SAO MUA")}',person('f','shock',1.55,SH,H),card('🗂️ Danh mục của Thảo','25 mã','Mỗi mã khoảng 4 triệu',PUR)))
S.append(pg(2,left(ttl('Danh mục của Thảo')+kv([('Tổng vốn','100 triệu','a'),('Số mã','25 mã','b'),('Mỗi mã','≈ 4 triệu','d')])+txt('Mua vì bạn rủ, vì nhóm bàn, vì thấy tăng.'))+who('f','happy',SH,H)+bub('"Nhiều mã<br>là an toàn<br>rồi!"','right:40px;top:60px',w=290),
 'Thảo có <b>100 triệu</b>, rải vào <b>25 mã</b>, mỗi mã khoảng <b>4 triệu</b>. Ai nhắc mã nào, Thảo mua một ít mã đó.'))
S.append(pg(3,left(ttl('Một mã tăng 50%')+kv([('Khoản 4 triệu thành','6 triệu','a'),('Tiền lãi','+2 triệu','b'),('Cả tài khoản tăng','+2%','d')])+txt('Mã tốt nhất cũng không tạo khác biệt.'))+who('f','neutral',SH,H),
 'Một mã Thảo chọn <b>tăng 50%</b>. Nhưng vì chỉ có 4 triệu trong đó, cả tài khoản chỉ tăng <b>2%</b>, chưa đủ bù cho các mã đang giảm.'))
S.append(pg(4,left(ttl('Việc phải theo dõi mỗi năm')+kv([('25 mã × 4 quý','100 báo cáo','a'),('Thảo đã đọc','0','d')])+big('100',RED,110)+txt('Có mã giảm 30% mà Thảo không biết vì sao.'))+who('f','sad',SH,H),
 'Mỗi năm có <b>100 báo cáo quý</b> cần đọc. Thảo không đọc nổi, nên <b>không biết mã nào đang tốt lên, mã nào xấu đi</b>.'))
S.append(pg(5,left(ttl('Với từng mã, Thảo tự hỏi:')+kv([('Vì sao mình mua?','?','a'),('Lý do đó còn đúng không?','?','b'),('Khi nào mình sẽ bán?','?','d')]))+mascot('"Đa dạng hóa<br>không phải<br>sưu tầm mã."',50),
 'Thảo chỉ giữ những mã <b>trả lời được cả 3 câu</b>. Muốn đa dạng rộng mà không theo dõi từng mã, có thể tìm hiểu <b>quỹ chỉ số (ETF)</b>.'))
S.append(final(head,foot,f'ĐỦ MÃ ĐỂ<br>{p_("HIỂU")}, KHÔNG<br>ĐỂ {r("SƯU TẦM")}','Khi chia danh mục, F0 nên nhớ:',['Mỗi mã cần một lý do mua viết ra','Chỉ giữ số mã mình theo dõi được','Mã quá nhỏ không tác động đến tài khoản','Muốn đa dạng rộng, tìm hiểu quỹ chỉ số'],PUR,'Gửi cho người bạn có<br>"bộ sưu tập" cổ phiếu 🗂️'))
EPS['tap44']=S

# ---------- TẬP 45: CHỈ BÁO ĐẸP TRÊN QUÁ KHỨ (Toàn) ----------
head,foot,pg=ep('CHUYỆN F0 · TẬP 45'); S=[]; SH='#7C3AED'
S.append(cover(head,foot,f'CHỈ BÁO THẮNG<br>{g_("9/10 LẦN")}, TÔI<br>{r("THUA")} KHI DÙNG THẬT',person('m','shock',1.55,SH),card('📈 Công thức của Toàn','9/10 → 2/6','Quá khứ khác thực tế',RED)))
S.append(pg(2,left(ttl('Toàn thử trên dữ liệu cũ')+kv([('Số cách đã thử','100 cách','a'),('Dữ liệu','1 mã, 1 năm','b'),('Cách đẹp nhất','9/10 thắng','d')]))+who('m','excited',SH)+bub('"Tìm ra<br>công thức<br>thắng rồi!"','right:40px;top:60px',w=290),
 'Toàn thử <b>100 cách kết hợp chỉ báo</b> trên dữ liệu 1 năm của 1 mã, rồi chọn cách đẹp nhất: <b>10 tín hiệu, thắng 9</b>.'))
S.append(pg(3,left(ttl('Đem ra dùng thật')+kv([('Số lệnh thật','6 lệnh','a'),('Thắng','2 lệnh','b'),('Thua','4 lệnh','d')])+big('2/6',RED,110))+who('m','sad',SH),
 'Toàn dùng công thức đó cho <b>6 lệnh thật</b>: thắng 2, thua 4. Con số 9/10 trên quá khứ <b>không lặp lại</b>.'))
S.append(pg(4,left(ttl('Thử nghĩ bằng đồng xu')+kv([('Tung xu cho 100 cách','×10 lần','a'),('1 cái thắng ≥ 9/10','≈ 1%','b'),('Có ít nhất 1 cái như vậy','≈ 66%','d')])+txt('Thử càng nhiều, càng dễ gặp một cách "đẹp" nhờ may.'))+who('m','neutral',SH),
 'Dù chỉ là tung đồng xu, thử <b>100 cách</b> thì khả năng có ít nhất một cách thắng 9/10 là khoảng <b>66%</b>. Đẹp chưa chắc là đúng.'))
S.append(pg(5,left(ttl('Trước khi tin một công thức:')+kv([('Số tín hiệu đủ nhiều chưa?','?','a'),('Thử trên giai đoạn, mã khác?','?','b'),('Có lý do hợp lý, hay trùng hợp?','?','d')]))+mascot('"Quá khứ đẹp<br>vì được chọn<br>sau khi biết."',50),
 'Hãy kiểm tra công thức trên <b>dữ liệu chưa dùng để chọn nó</b>: giai đoạn khác, mã khác. Và nhớ tính cả <b>phí, thuế</b>.'))
S.append(final(head,foot,f'ĐẸP TRÊN<br>{r("QUÁ KHỨ")}<br>CHƯA CHẮC ĐÚNG','Trước khi dùng một chỉ báo "thần thánh", F0 nên nhớ:',['10 lần là quá ít để tin','Thử càng nhiều cách càng dễ gặp may','Kiểm tra trên dữ liệu chưa dùng','Tính cả phí và thuế khi đánh giá'],RED,'Gửi cho người bạn vừa tìm ra<br>"công thức bất bại" 📈'))
EPS['tap45']=S

# ---------- TẬP 46: ĐUỔI THEO NGÀNH NĂM NGOÁI (Yến) ----------
head,foot,pg=ep('CHUYỆN F0 · TẬP 46'); S=[]; SH='#B45309'
S.append(cover(head,foot,f'NGÀNH {g_("TĂNG 80%")}<br>NĂM NGOÁI, NĂM<br>NAY TÔI {r("DỒN HẾT")}',person('f','shock',1.55,SH,H),card('🔥 Nhóm ngành X','+80% → −30%','Yến mua sau khi tăng',RED)))
S.append(pg(2,left(ttl('📊 Bảng xếp hạng năm ngoái')+kv([('Nhóm ngành X','+80%','b'),('Lợi nhuận cả ngành','+20%','a')])+txt('Giá tăng nhanh gấp 4 lần lợi nhuận.'))+who('f','excited',SH,H)+bub('"Ngành này<br>đang thời,<br>dồn hết!"','right:40px;top:60px',w=290),
 'Nhóm cổ phiếu ngành X <b>tăng 80%</b> năm ngoái, đứng đầu bảng. Đầu năm nay Yến dồn <b>100 triệu</b> vào nhóm này.'))
S.append(pg(3,left(ttl('Yến không để ý định giá')+kv([('P/E đầu năm ngoái','10 lần','a'),('Giá ×1,8 ÷ lãi ×1,2','×1,5','b'),('P/E lúc Yến mua','15 lần','d')])+txt('Phần lớn tin tốt đã nằm trong giá.'))+who('f','neutral',SH,H),
 'Giá tăng 80% trong khi lãi chỉ tăng 20%, nên P/E từ <b>10 lên 15 lần</b>. Yến mua ở mức giá <b>đắt hơn nhiều</b> so với năm trước.'))
S.append(pg(4,left(ttl('Cuối năm nay')+kv([('Nhóm ngành X','−30%','b'),('100 triệu của Yến còn','70 triệu','d'),('Cần tăng để về vốn','+43%','a')])+big('−30%',RED,96)+txt('Người mua từ đầu năm ngoái vẫn lãi 26%.'))+who('f','sad',SH,H),
 'Năm nay nhóm X <b>giảm 30%</b>, Yến còn <b>70 triệu</b>. Cùng một ngành, người mua từ năm trước vẫn lãi <b>26%</b>, Yến mua muộn thì lỗ.'))
S.append(pg(5,left(ttl('Trước khi mua ngành "hot":')+kv([('Giá tăng nhanh hơn lãi?','?','a'),('P/E giờ so với trước ra sao?','?','b'),('Mình mua vì lý do gì?','?','d')]))+mascot('"Thành tích<br>năm ngoái đã<br>nằm trong giá."',50),
 'Ngành tăng mạnh năm trước <b>không hứa hẹn gì</b> cho năm sau. Hãy xem <b>định giá lúc mình mua</b>, không phải thành tích đã qua.'))
S.append(final(head,foot,f'NĂM NGOÁI<br>{g_("TĂNG MẠNH")}<br>{r("KHÔNG HỨA")} NĂM NAY','Khi muốn mua ngành đang "hot", F0 nên nhớ:',['Thành tích cũ không hứa năm sau','So tốc độ tăng giá với tăng lợi nhuận','Mua muộn thì gánh rủi ro lớn hơn','Không dồn hết vốn vào một ngành'],RED,'Gửi cho người bạn hay<br>"đu" ngành hot 🔥'))
EPS['tap46']=S

# ---------- TẬP 47: BIỂU ĐỒ 5 NGÀY (Huy) ----------
head,foot,pg=ep('CHUYỆN F0 · TẬP 47'); S=[]; SH='#15803D'
S.append(cover(head,foot,f'NHÌN BIỂU ĐỒ<br>{p_("5 NGÀY")}, TÔI TƯỞNG<br>MÃ {g_("ĐANG TĂNG")}',person('m','shock',1.55,SH),card('📉 Mã H trong 1 năm','−50%','5 ngày gần nhất +15%',RED)))
S.append(pg(2,left(ttl('Biểu đồ Huy xem')+kv([('Khung thời gian','5 ngày','a'),('Giá 5 ngày trước','17.400đ','b'),('Giá hôm nay','20.000đ (+15%)','d')]))+who('m','excited',SH)+bub('"Đường đi<br>lên dựng<br>đứng!"','right:40px;top:60px',w=290),
 'Huy mở biểu đồ <b>5 ngày</b> của mã H: một đường dốc lên, <b>+15%</b>. Huy mua <b>2.000 cổ phiếu</b> giá 20.000đ, hết <b>40 triệu</b>.'))
S.append(pg(3,left(ttl('Kéo khung thời gian ra')+kv([('5 ngày','+15%','b'),('3 tháng (từ 25.000đ)','−20%','a'),('1 năm (từ 40.000đ)','−50%','d')])+txt('Cùng một mã, ba bức tranh khác nhau.'))+who('m','neutral',SH),
 'Xem khung <b>3 tháng</b>, mã H giảm 20%. Xem khung <b>1 năm</b>, giảm 50%. Nhịp tăng 5 ngày chỉ là <b>một đoạn hồi trong xu hướng giảm</b>.'))
S.append(pg(4,left(ttl('Hai tuần sau')+kv([('Giá mã H','16.000đ','a'),('40 triệu của Huy còn','32 triệu','d')])+big('−20%',RED,110)+txt('Giá quay lại đi theo xu hướng lớn.'))+who('m','sad',SH),
 'Nhịp hồi kết thúc, giá về <b>16.000đ</b>. Huy mất <b>8 triệu</b>. Biểu đồ ngắn và trục giá phóng to làm 15% trông như <b>"dựng đứng"</b>.'))
S.append(pg(5,left(ttl('Trước khi đọc một biểu đồ:')+kv([('Đang xem khung bao lâu?','?','a'),('Xu hướng 1 năm là gì?','?','b'),('Trục giá có bị phóng to?','?','d')]))+mascot('"Lùi ra xa<br>mới thấy<br>con dốc thật."',50),
 'Hãy xem <b>từ khung dài đến khung ngắn</b>: khung năm cho biết xu hướng, khung ngày chỉ là nhịp. Đừng để <b>một đoạn ngắn</b> quyết định thay mình.'))
S.append(final(head,foot,f'XEM CẢ<br>{p_("KHUNG DÀI")}<br>TRƯỚC KHI MUA','Khi nhìn biểu đồ giá, F0 nên nhớ:',['Luôn xem nhiều khung thời gian','Khung dài cho biết xu hướng chính','Nhịp hồi ngắn hay xuất hiện khi giảm','Để ý trục giá trước khi kết luận'],PUR,'Gửi cho người bạn chỉ<br>xem biểu đồ 5 ngày 📉'))
EPS['tap47']=S
exec(_main)
