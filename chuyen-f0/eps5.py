# Chuyện F0 tập 34–40 (Claude tự soạn 23/12/2026 theo OPS.md §5.5, Sally cho phép không cần duyệt từ 17/12).
# Dựng ảnh: python3 chuyen-f0/eps5.py chuyen-f0 [tap34,tap35]   (chuẩn bị như OPS.md §5.5 mục 3)
import os
HERE5=os.path.dirname(os.path.abspath(__file__))
_s=open(os.path.join(HERE5,'eps3.py')).read()
_pre,_rest=_s.split('\n# ---------- TẬP 13',1)
_main='async def main():'+_rest.split('async def main():',1)[1]
__file__=os.path.join(HERE5,'eps3.py'); exec(_pre)
def r(t): return f'<span style="color:{RED}">{t}</span>'
def g_(t): return f'<span style="color:{GRN}">{t}</span>'
def p_(t): return f'<span style="color:{PUR}">{t}</span>'
H='#3F2A1E'
def big(t,c,fs=110): return f'<div style="margin-top:26px;font-family:Anton;font-size:{fs}px;color:{c};line-height:1.1">{t}</div>'

# ---------- TẬP 34: CỔ TỨC 20% TÍNH TRÊN MỆNH GIÁ (Linh) ----------
head,foot,pg=ep('CHUYỆN F0 · TẬP 34'); S=[]; SH='#0E7490'
S.append(cover(head,foot,f'CỔ TỨC {g_("20%")},<br>TIỀN VỀ TÀI<br>KHOẢN CHỈ {r("2,5%")}',person('f','shock',1.55,SH,H),card('💰 Cổ tức của Linh','2 triệu','Linh tưởng: 16 triệu',RED)))
S.append(pg(2,left(ttl('📢 Công ty L công bố')+kv([('Cổ tức tiền mặt','20%','b'),('Giá cổ phiếu','80.000đ','a'),('Linh mua 1.000 cp','80 triệu','d')]))+who('f','happy',SH,H)+bub('"20% của<br>80 triệu là<br>16 triệu!"','right:40px;top:60px',w=290),
 'Linh đọc tin công ty L trả <b>cổ tức 20%</b>. Giá đang <b>80.000đ</b>, Linh mua <b>1.000 cổ phiếu</b>, hết 80 triệu, chờ nhận 16 triệu.'))
S.append(pg(3,left(ttl('20% tính trên mệnh giá')+kv([('Mệnh giá mỗi cổ phiếu','10.000đ','a'),('20% × 10.000đ','2.000đ/cp','b'),('1.000 cp × 2.000đ','2 triệu','d')])+txt('Không phải 20% của giá thị trường.'))+who('f','shock',SH,H),
 'Ở Việt Nam, tỷ lệ cổ tức thường công bố theo <b>% mệnh giá 10.000đ</b>. Cổ tức 20% nghĩa là <b>2.000đ mỗi cổ phiếu</b>, dù giá đang là bao nhiêu.'))
S.append(pg(4,left(ttl('Tính trên giá Linh mua')+kv([('Cổ tức nhận được','2.000đ','b'),('Giá Linh trả','80.000đ','a'),('2.000 ÷ 80.000','2,5%','d')])+big('2,5%',RED,96)+txt('Chưa trừ thuế.'))+who('f','sad',SH,H),
 'So với số tiền bỏ ra, cổ tức chỉ là <b>2,5%</b>, không phải 20%. Linh nhận khoảng <b>2 triệu</b> (trước thuế), thay vì 16 triệu như đã tưởng.'))
S.append(pg(5,left(ttl('Tỷ suất cổ tức =')+kv([('Cổ tức tiền mỗi cp','①','a'),('÷ Giá thị trường','②','b'),('= % trên tiền bạn bỏ ra','③','d')]))+mascot('"Nhìn số đồng,<br>đừng chỉ nhìn<br>số %."',50),
 'Cùng cổ tức 2.000đ: mua giá 20.000đ là <b>10%</b>, mua giá 80.000đ chỉ <b>2,5%</b>. Muốn biết cổ tức cao hay thấp, hãy <b>chia cho giá bạn mua</b>.'))
S.append(final(head,foot,f'CỔ TỨC 20%<br>{r("CHƯA CHẮC")}<br>LÀ 20%','Khi đọc tin chia cổ tức, F0 nên nhớ:',['% cổ tức thường tính trên mệnh giá 10.000đ','Đổi ra số đồng nhận được mỗi cổ phiếu','Chia cho giá mua để ra tỷ suất thật','Ngày GDKHQ giá được điều chỉnh giảm'],RED,'Gửi cho người bạn mê<br>"cổ tức khủng" 💰'))
EPS['tap34']=S

# ---------- TẬP 35: LÃI 20% SAU 4 NĂM (Bảo) ----------
head,foot,pg=ep('CHUYỆN F0 · TẬP 35'); S=[]; SH='#4D7C0F'
S.append(cover(head,foot,f'{g_("LÃI 20%")}, TÔI<br>TƯỞNG HƠN<br>GỬI TIẾT KIỆM',person('m','excited',1.55,SH),card('📈 Tài khoản của Bảo','+20%','Nhưng mất 4 năm',PUR)))
S.append(pg(2,left(ttl('Tài khoản của Bảo')+kv([('Vốn bỏ vào','100 triệu','a'),('Sau 4 năm','120 triệu','b')])+big('+20%',GRN,110))+who('m','cool',SH)+bub('"Lãi 20%,<br>gấp mấy lần<br>tiết kiệm!"','right:40px;top:60px',w=290),
 'Bảo mua cổ phiếu <b>100 triệu</b>, giữ <b>4 năm</b>, giờ thành <b>120 triệu</b>. Bảo khoe với cả nhà: "Lãi 20%, hơn hẳn gửi ngân hàng."'))
S.append(pg(3,left(ttl('Quy ra mỗi năm')+kv([('20% trong 1 năm','20%/năm','a'),('20% trong 4 năm','≈ 4,7%/năm','d')])+txt('Thời gian càng dài, cùng một con số càng "nhỏ" đi.'))+who('m','neutral',SH),
 'Con số 20% chưa nói lên điều gì nếu không kèm <b>thời gian</b>. Lãi 20% trong 4 năm chỉ tương đương khoảng <b>4,7% mỗi năm</b> (tính lãi kép).'))
S.append(pg(4,left(ttl('Giả sử gửi 5%/năm, lãi nhập gốc')+kv([('Năm 1','105,0 tr','a'),('Năm 2','110,3 tr','a'),('Năm 3','115,8 tr','b'),('Năm 4','121,6 tr','d')])+txt('Cổ phiếu của Bảo: 120 triệu.'))+who('m','shock',SH),
 'Với mức giả định <b>5%/năm</b>, sau 4 năm khoản tiết kiệm đạt khoảng <b>121,6 triệu</b>, nhỉnh hơn cổ phiếu của Bảo, mà <b>rủi ro thấp hơn nhiều</b>.'))
S.append(pg(5,left(ttl('Cách tính %/năm:')+kv([('Giá trị cuối ÷ vốn','1,2','a'),('Mũ 1/số năm','1,2^(1/4)','b'),('Trừ 1','≈ 4,7%','d')]))+mascot('"Lãi bao nhiêu<br>phải hỏi thêm:<br>trong bao lâu?"',50),
 'Chưa tính cổ tức, phí, thuế. Điều quan trọng là <b>so cùng đơn vị %/năm</b>, và so với lựa chọn khác <b>có rủi ro thấp hơn</b>.'))
S.append(final(head,foot,f'LÃI BAO NHIÊU,<br>{p_("TRONG")}<br>{p_("BAO LÂU")}?','Khi đánh giá hiệu quả đầu tư, F0 nên nhớ:',['Luôn quy lợi nhuận ra %/năm','Tính cả cổ tức, phí và thuế','So với tiết kiệm và VN-Index cùng kỳ','Rủi ro cao hơn cần lãi cao hơn'],PUR,'Gửi cho người bạn hay<br>khoe "lãi 20%" 📈'))
EPS['tap35']=S

# ---------- TẬP 36: LÃI ĐỘT BIẾN MỘT LẦN (Trang) ----------
head,foot,pg=ep('CHUYỆN F0 · TẬP 36'); S=[]; SH='#BE185D'
S.append(cover(head,foot,f'LỢI NHUẬN<br>{g_("TĂNG 300%")},<br>NĂM SAU {r("VỀ ĐẤT")}',person('f','shock',1.55,SH),card('🏭 Công ty S','+300%','Nhờ bán 1 lô đất',RED)))
S.append(pg(2,left(ttl('📰 Công ty S báo lãi')+kv([('Năm trước','50 tỷ','a'),('Năm nay','200 tỷ','b'),('Tăng trưởng','+300%','d')]))+who('f','excited',SH)+bub('"Lãi gấp 4,<br>mua ngay<br>kẻo lỡ!"','right:40px;top:60px',w=290),
 'Trang thấy công ty S báo <b>lợi nhuận 200 tỷ</b>, gấp 4 năm trước. Trang mua <b>2.000 cổ phiếu</b> giá 30.000đ, hết <b>60 triệu</b>.'))
S.append(pg(3,left(ttl('Mở báo cáo ra xem')+kv([('Lãi kinh doanh chính','50 tỷ','a'),('Lãi bán 1 lô đất','150 tỷ','b'),('Tổng','200 tỷ','d')])+txt('Kinh doanh chính: không tăng đồng nào.'))+who('f','shock',SH),
 'Trong 200 tỷ có <b>150 tỷ là lãi bán đất</b>, chỉ có <b>một lần</b>. Lợi nhuận từ kinh doanh chính vẫn là <b>50 tỷ</b>, giống hệt năm trước.'))
S.append(pg(4,left(ttl('Một năm sau')+kv([('Lợi nhuận về lại','50 tỷ','a'),('So với năm trước','−75%','b'),('Giá cổ phiếu','21.000đ','d')])+big('−30%',RED,96)+txt('60 triệu còn 42 triệu.'))+who('f','sad',SH),
 'Không còn đất để bán, lợi nhuận <b>giảm 75%</b> về 50 tỷ. Giá cổ phiếu từ 30.000đ còn <b>21.000đ</b>. Trang mất <b>18 triệu</b>.'))
S.append(pg(5,left(ttl('Lãi tăng mạnh? Hỏi thêm:')+kv([('Lãi đến từ đâu?','?','a'),('Có lặp lại năm sau?','?','b'),('Kinh doanh chính tăng không?','?','d')]))+mascot('"Lãi một lần<br>không làm nên<br>tăng trưởng."',50),
 'Bán tài sản, hoàn nhập dự phòng, lãi tỷ giá... có thể làm lợi nhuận <b>tăng vọt trong một kỳ</b>. Hãy tách riêng <b>lãi từ kinh doanh chính</b> để xem.'))
S.append(final(head,foot,f'XEM LÃI<br>{r("TỪ ĐÂU RA")}<br>TRƯỚC KHI MUA','Khi thấy lợi nhuận tăng đột biến, F0 nên nhớ:',['Đọc thuyết minh, đừng chỉ đọc tiêu đề','Tách lãi bất thường khỏi lãi kinh doanh','Lãi một lần không lặp lại năm sau','So lợi nhuận nhiều năm, không chỉ 1 năm'],RED,'Gửi cho người bạn hay<br>mua theo tin "lãi khủng" 🏭'))
EPS['tap36']=S

# ---------- TẬP 37: NỢ VAY NUỐT LỢI NHUẬN (Hưng) ----------
head,foot,pg=ep('CHUYỆN F0 · TẬP 37'); S=[]; SH='#334155'
S.append(cover(head,foot,f'DOANH THU<br>{g_("VẪN TĂNG")}, SAO<br>LÃI {r("GIẢM 45%")}?',person('m','shock',1.55,SH),card('🏗️ Công ty N','Nợ 1.000 tỷ','Lãi suất tăng',RED)))
S.append(pg(2,left(ttl('Hưng chỉ nhìn doanh thu')+kv([('Doanh thu năm 1','1.000 tỷ','a'),('Doanh thu năm 2','1.100 tỷ','b'),('Tăng','+10%','d')]))+who('m','happy',SH)+bub('"Bán ngày<br>càng nhiều,<br>chắc ăn!"','right:40px;top:60px',w=290),
 'Hưng thấy công ty N <b>doanh thu tăng đều</b> nên mua <b>50 triệu</b> cổ phiếu. Hưng không để ý công ty đang <b>vay nợ 1.000 tỷ</b>.'))
S.append(pg(3,left(ttl('Năm 1 · lãi suất 8%')+kv([('Lãi trước lãi vay','120 tỷ','a'),('Lãi vay 8% × 1.000 tỷ','−80 tỷ','b'),('Lợi nhuận trước thuế','40 tỷ','d')])+txt('Hai phần ba lợi nhuận đã dùng để trả lãi.'))+who('m','neutral',SH),
 'Năm 1, công ty làm ra <b>120 tỷ</b> trước lãi vay, nhưng phải trả <b>80 tỷ tiền lãi</b>. Phần còn lại cho cổ đông chỉ <b>40 tỷ</b>.'))
S.append(pg(4,left(ttl('Năm 2 · lãi suất lên 11%')+kv([('Lãi trước lãi vay (+10%)','132 tỷ','a'),('Lãi vay 11% × 1.000 tỷ','−110 tỷ','b'),('Lợi nhuận trước thuế','22 tỷ','d')])+big('−45%',RED,96))+who('m','sad',SH),
 'Năm 2 kinh doanh vẫn tốt hơn <b>10%</b>. Nhưng lãi suất tăng, tiền lãi vay lên <b>110 tỷ</b>. Lợi nhuận <b>giảm 45%</b>, giá cổ phiếu giảm theo.'))
S.append(pg(5,left(ttl('Xem thêm sức khỏe nợ:')+kv([('Nợ vay ÷ vốn chủ sở hữu','?','a'),('Khả năng trả lãi','1,5 → 1,2 lần','b'),('Nợ ngắn hạn sắp đáo hạn','?','d')]))+mascot('"Nợ nhiều thì<br>lãi suất nhích<br>là đau ngay."',50),
 'Vay nợ giúp công ty lớn nhanh khi thuận lợi, nhưng làm lợi nhuận <b>nhạy với lãi suất</b>. Khả năng trả lãi của N giảm từ <b>1,5 lần xuống 1,2 lần</b>.'))
S.append(final(head,foot,f'DOANH THU TĂNG<br>{r("CHƯA ĐỦ")}<br>ĐỂ YÊN TÂM','Trước khi mua công ty vay nhiều, F0 nên nhớ:',['Xem tổng nợ vay so với vốn chủ','So chi phí lãi vay với lợi nhuận','Lãi suất tăng, công ty nợ nhiều chịu trước','Đọc cả bảng cân đối, không chỉ doanh thu'],RED,'Gửi cho người bạn chỉ<br>nhìn doanh thu 🏗️'))
EPS['tap37']=S

# ---------- TẬP 38: CHỈ ĐỌC TIN TỐT (Ngọc) ----------
head,foot,pg=ep('CHUYỆN F0 · TẬP 38'); S=[]; SH='#7C3AED'
S.append(cover(head,foot,f'TÔI CHỈ ĐỌC<br>{g_("TIN TỐT")} VỀ MÃ<br>MÌNH ĐANG {r("GIỮ")}',person('f','happy',1.55,SH,H),card('📱 Nhóm "Cổ đông R"','100% lạc quan','Tin xấu bị bỏ qua',RED)))
S.append(pg(2,left(ttl('Bảng tin của Ngọc')+kv([('"R sắp có hợp đồng lớn"','👍','a'),('"Giá này là quá rẻ"','👍','a'),('"Ai bán giờ sẽ hối hận"','👍','b'),('"LN quý giảm 40%"','🙈','d')]))+who('f','happy',SH,H)+bub('"Toàn tin<br>tốt, giữ<br>chắc tay!"','right:40px;top:60px',w=290),
 'Ngọc mua <b>100 triệu</b> mã R rồi vào nhóm "Cổ đông R". Ở đó ai cũng đang giữ R. Ngọc đọc <b>tin tốt thì thích, tin xấu thì lướt qua</b>.'))
S.append(pg(3,left(ttl('Những tin Ngọc lướt qua')+kv([('Lợi nhuận quý giảm 40%','✗','a'),('Hàng tồn kho tăng mạnh','✗','b'),('Lãnh đạo bán bớt cổ phiếu','✗','d')])+txt('"Chắc tin của bên muốn gom hàng."'))+who('f','neutral',SH,H),
 'Mỗi tin xấu, Ngọc lại tìm được lý do để <b>không tin</b>. Nhóm cũng nói vậy. Càng đọc, Ngọc càng <b>chắc chắn mình đúng</b>.'))
S.append(pg(4,left(ttl('Sau 6 tháng')+kv([('Vốn ban đầu','100 triệu','a'),('Hiện tại','65 triệu','d')])+big('−35%',RED,110)+txt('Những tin xấu ấy đều là thật.'))+who('f','sad',SH,H),
 'Giá mã R <b>giảm 35%</b>. Tin xấu đã có từ sớm, ngay trước mắt Ngọc. Chỉ là Ngọc <b>không muốn nhìn thấy</b>.'))
S.append(pg(5,left(ttl('Ngọc tập thói quen mới:')+kv([('Đọc ít nhất 1 ý kiến ngược','✓','a'),('Tự hỏi: mình sai ở đâu?','✓','b'),('Viết trước điều kiện để bán','✓','d')]))+mascot('"Tin làm mình<br>khó chịu thường<br>đáng đọc nhất."',50),
 'Ai cũng thích nghe điều <b>khớp với suy nghĩ của mình</b>. Nhưng khi đã cầm cổ phiếu, tin xấu mới là tin <b>cần đọc kỹ nhất</b>.'))
S.append(final(head,foot,f'ĐỌC CẢ<br>{p_("TIN XẤU")}<br>VỀ MÃ MÌNH GIỮ','Để không tự bịt mắt mình, F0 nên nhớ:',['Nhóm toàn người cùng giữ dễ thiên lệch','Tìm cả lý do để không mua','Tin xấu cần kiểm chứng, không phải gạt bỏ','Viết điều kiện bán trước khi mua'],PUR,'Gửi cho người bạn chỉ<br>nghe tin tốt 🙈'))
EPS['tap38']=S

# ---------- TẬP 39: MUA THEO KHỐI NGOẠI (Tâm) ----------
head,foot,pg=ep('CHUYỆN F0 · TẬP 39'); S=[]; SH='#B45309'
S.append(cover(head,foot,f'{g_("KHỐI NGOẠI")} MUA,<br>TÔI MUA THEO,<br>HỌ {r("BÁN TRƯỚC")}',person('m','shock',1.55,SH),card('🌏 Mã F','−15%','Sau khi mua theo',RED)))
S.append(pg(2,left(ttl('📊 Bảng tin hôm đó')+kv([('Khối ngoại mua ròng','5 phiên liền','b'),('Tâm mua 2.000 cp','40.000đ','a'),('Tổng tiền','80 triệu','d')]))+who('m','excited',SH)+bub('"Khối ngoại<br>mua là phải<br>có lý do!"','right:40px;top:60px',w=290),
 'Tâm thấy <b>khối ngoại mua ròng mã F 5 phiên liền</b>. "Họ có đội phân tích, chắc biết điều gì đó." Tâm mua <b>80 triệu</b>.'))
S.append(pg(3,left(ttl('Khối ngoại là ai?')+kv([('Quỹ đầu tư dài hạn','🏦','a'),('Quỹ ETF mua theo chỉ số','📑','b'),('Cá nhân nước ngoài','👤','d')])+txt('Mỗi bên một lý do, một thời hạn.'))+who('m','neutral',SH),
 '"Khối ngoại" là <b>nhiều nhà đầu tư khác nhau</b> gộp lại. Có bên mua vì <b>cơ cấu danh mục</b>, có bên mua ngắn hạn. Không ai báo trước khi bán.'))
S.append(pg(4,left(ttl('Ba tuần sau')+kv([('Khối ngoại chuyển sang','bán ròng','a'),('Giá mã F','34.000đ','b'),('80 triệu của Tâm còn','68 triệu','d')])+big('−15%',RED,96))+who('m','sad',SH),
 'Khối ngoại <b>chuyển sang bán ròng</b>, giá về <b>34.000đ</b>. Tâm lỗ <b>12 triệu</b>. Dữ liệu mua ròng Tâm thấy là <b>chuyện đã xảy ra</b>, không phải dự báo.'))
S.append(pg(5,left(ttl('Dòng tiền ngoại chỉ để:')+kv([('Biết thị trường đang ra sao','✓','a'),('Gợi ý mã để tự tìm hiểu','✓','b'),('Thay cho lý do mua của mình','✗','d')]))+mascot('"Hiểu vì sao<br>mình mua, đừng<br>chỉ biết ai mua."',50),
 'Khối ngoại cũng có lúc sai, và họ có <b>mục tiêu, thời hạn khác bạn</b>. Hãy dùng dữ liệu đó để <b>bắt đầu tìm hiểu</b>, không phải để kết thúc.'))
S.append(final(head,foot,f'ĐỪNG MUA<br>{r("CHỈ VÌ")}<br>AI ĐÓ ĐÃ MUA','Khi nhìn dòng tiền khối ngoại, F0 nên nhớ:',['Khối ngoại gồm nhiều bên, nhiều lý do','Mua ròng hôm qua không hứa giá ngày mai','Họ không báo trước khi bán','Vẫn cần lý do mua của riêng mình'],RED,'Gửi cho người bạn hay<br>"đu" khối ngoại 🌏'))
EPS['tap39']=S

# ---------- TẬP 40: BÁN MÃ LÃI, GIỮ MÃ LỖ (Thư) ----------
head,foot,pg=ep('CHUYỆN F0 · TẬP 40'); S=[]; SH='#15803D'
S.append(cover(head,foot,f'BÁN {g_("MÃ LÃI")},<br>GIỮ {r("MÃ LỖ")}:<br>NHỔ HOA, TƯỚI CỎ',person('f','shock',1.55,SH,H),card('🌷 Danh mục của Thư','−15 triệu','So với cách ngược lại',RED)))
S.append(pg(2,left(ttl('Thư muốn bán bớt 1 mã')+kv([('Mã A: vốn 50 triệu','+20%','b'),('Mã B: vốn 50 triệu','−20%','a')])+txt('Mã A: lợi nhuận quý tăng.<br>Mã B: lợi nhuận quý giảm.'))+who('f','neutral',SH,H)+bub('"Bán mã lãi<br>cho chắc, mã<br>lỗ chờ lên!"','right:40px;top:60px',w=300),
 'Thư muốn <b>bán bớt một mã</b>. Mã A đang <b>lãi 20%</b>, mã B đang <b>lỗ 20%</b>. Bán B thì "đau", nên Thư bán A cho "chắc ăn".'))
S.append(pg(3,left(ttl('Thư đã làm')+kv([('Bán A, thu về','60 triệu','b'),('Giữ B, đang có','40 triệu','a')])+txt('Thư chọn theo lãi lỗ của mình, không theo tình hình công ty.'))+who('f','happy',SH,H),
 'Thư nhìn <b>giá vốn của mình</b> để quyết định. Còn câu hỏi "công ty nào đang tốt lên?" thì Thư <b>chưa hỏi</b>.'))
S.append(pg(4,left(ttl('6 tháng sau')+kv([('Mã A tăng thêm 15%','60 → 69 tr','a'),('Mã B giảm thêm 15%','40 → 34 tr','a'),('Cách Thư làm: 60 + 34','94 triệu','b'),('Nếu bán B: 40 + 69','109 triệu','d')])+big('−15 triệu',RED,80))+who('f','sad',SH,H),
 'Lần này giá đi theo đúng xu hướng kinh doanh: A <b>tăng tiếp</b>, B <b>giảm tiếp</b>. So với bán B giữ A, Thư <b>kém 15 triệu</b>.'))
S.append(pg(5,left(ttl('Trước khi chọn mã để bán:')+kv([('Lý do mua còn đúng không?','?','a'),('Công ty tốt lên hay xấu đi?','?','b'),('Nếu chưa có, giờ có mua?','?','d')]))+mascot('"Giá vốn của bạn,<br>thị trường không<br>quan tâm."',50),
 'Kết quả có thể khác trong lần sau. Nhưng quyết định nên dựa trên <b>triển vọng của công ty</b>, không phải trên việc <b>mình đang lãi hay lỗ</b>.'))
S.append(final(head,foot,f'ĐỪNG {g_("NHỔ HOA")}<br>ĐỂ {r("TƯỚI CỎ")}<br>DẠI','Khi phải chọn mã để bán, F0 nên nhớ:',['Giá vốn không quyết định mã nào tốt','Xem công ty đang tốt lên hay xấu đi','Hỏi: nếu chưa có, giờ có mua không?','Bán vì lý do, không vì cảm giác'],GRN,'Gửi cho người bạn hay<br>"chốt lời cho chắc" 🌷'))
EPS['tap40']=S
exec(_main)
