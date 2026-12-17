# Chuyện F0 tập 27–33 (bản soạn 17/12/2026, CHỜ SALLY DUYỆT).
# Dựng ảnh: python3 chuyen-f0/eps4.py chuyen-f0 [tap27,tap28]   (cần chuẩn bị như eps3.py)
import os
HERE4=os.path.dirname(os.path.abspath(__file__))
_s=open(os.path.join(HERE4,'eps3.py')).read()
_pre,_rest=_s.split('\n# ---------- TẬP 13',1)
_main='async def main():'+_rest.split('async def main():',1)[1]
__file__=os.path.join(HERE4,'eps3.py'); exec(_pre)
def r(t): return f'<span style="color:{RED}">{t}</span>'
def g_(t): return f'<span style="color:{GRN}">{t}</span>'
def p_(t): return f'<span style="color:{PUR}">{t}</span>'
H='#3F2A1E'
def big(t,c,fs=110): return f'<div style="margin-top:26px;font-family:Anton;font-size:{fs}px;color:{c};line-height:1.1">{t}</div>'

# ---------- TẬP 27: LỖ 50% CẦN LÃI 100% (Dũng) ----------
head,foot,pg=ep('CHUYỆN F0 · TẬP 27'); S=[]; SH='#0E7490'
S.append(cover(head,foot,f'LỖ {r("50%")}, TÔI<br>TƯỞNG LÃI 50%<br>LÀ {g_("VỀ BỜ")}',person('m','excited',1.55,SH),card('📱 Tài khoản của Dũng','75 triệu','Vốn ban đầu 100 triệu',RED)))
S.append(pg(2,left(ttl('Tài khoản của Dũng')+kv([('Vốn ban đầu','100 triệu','a'),('Sau khi giảm 50%','50 triệu','d')])+big('−50%',RED,96))+who('m','sad',SH)+bub('"Lãi lại 50%<br>là hòa vốn<br>thôi mà!"','right:40px;top:60px',w=300),
 'Dũng bỏ <b>100 triệu</b> vào cổ phiếu, giá giảm một nửa, còn <b>50 triệu</b>. Dũng tự nhủ: "Mất 50% thì chỉ cần lãi lại 50%."'))
S.append(pg(3,left(ttl('Cổ phiếu tăng lại 50%')+kv([('Đang có','50 triệu','a'),('Lãi 50% của 50 triệu','+25 triệu','b'),('Tổng cộng','75 triệu','d')])+txt('Vẫn thiếu 25 triệu.'))+who('m','shock',SH),
 'Giá tăng lại đúng 50% thật. Nhưng tài khoản chỉ có <b>75 triệu</b>. Vì 50% lần này được tính trên <b>50 triệu</b>, không phải 100 triệu.'))
S.append(pg(4,left(ttl('Lỗ bao nhiêu, cần lãi bấy nhiêu?')+kv([('Lỗ 10%','cần +11%','a'),('Lỗ 20%','cần +25%','a'),('Lỗ 30%','cần +43%','b'),('Lỗ 50%','cần +100%','d')]))+who('m','sad',SH),
 'Muốn về lại 100 triệu, Dũng cần lãi <b>100%</b>, tức gấp đôi số tiền còn lại. <b>Lỗ càng sâu, đường về càng dốc.</b>'))
S.append(pg(5,left(ttl('Trước khi mua, tự hỏi:')+kv([('Sai thì mất tối đa bao nhiêu?','?','a'),('Mình có chịu được không?','?','b'),('Mã này chiếm mấy % vốn?','?','d')]))+mascot('"Giữ vốn trước,<br>kiếm lời sau."',60),
 'Không ai tránh được mọi lệnh lỗ. Nhưng giữ khoản lỗ <b>ở mức nhỏ</b> giúp bạn còn vốn và <b>còn cơ hội làm lại</b>.'))
S.append(final(head,foot,f'LỖ CÀNG SÂU,<br>{r("ĐƯỜNG VỀ")}<br>CÀNG DỐC','Về toán học của thua lỗ, F0 nên nhớ:',['Lỗ 50% cần lãi 100% mới hòa vốn','Xác định mức lỗ tối đa trước khi mua','Đừng dồn hết vốn vào một mã','Giữ vốn quan trọng hơn gỡ nhanh'],RED,'Gửi cho người bạn đang<br>“chờ về bờ” 🚣'))
EPS['tap27']=S

# ---------- TẬP 28: GIẢ DANH XIN OTP (Thảo) ----------
head,foot,pg=ep('CHUYỆN F0 · TẬP 28'); S=[]; SH='#BE185D'
S.append(cover(head,foot,f'ĐỌC {r("MÃ OTP")}<br>CHO “NHÂN VIÊN”,<br>TÔI MẤT<br>{r("80 TRIỆU")}',person('f','shock',1.55,SH,H),card('📞 Cuộc gọi 4 phút','−80 triệu','“Em hỗ trợ chị ngay”',RED)))
S.append(pg(2,left(ttl('📞 Số lạ gọi đến')+kv([('Đọc đúng họ tên Thảo','✓','a'),('Biết Thảo chơi chứng khoán','✓','b')])+txt('"Tài khoản của chị sắp bị khóa, em hỗ trợ xác minh ngay nhé!"',32))+who('f','neutral',SH,H)+bub('"Họ biết cả<br>tên mình,<br>chắc thật!"','right:40px;top:60px',w=300),
 'Một người tự xưng là <b>nhân viên công ty chứng khoán</b> gọi cho Thảo. Họ đọc đúng họ tên và nói tài khoản <b>sắp bị khóa</b>.'))
S.append(pg(3,left(ttl('Từng bước một:')+kv([('1. Gửi link “xác minh”','','a'),('2. Thảo nhập mật khẩu','','b'),('3. Thảo đọc mã OTP','','d')])+txt('Trang web giống hệt trang thật.'))+who('f','neutral',SH,H),
 'Thảo bấm vào đường link họ gửi, <b>nhập tài khoản và mật khẩu</b>, rồi đọc luôn <b>mã OTP</b> vừa về điện thoại. Cuộc gọi chỉ dài 4 phút.'))
S.append(pg(4,left(ttl('10 phút sau')+kv([('Đăng nhập từ thiết bị lạ','⚠️','a'),('Tiền trong tài khoản','0đ','d')])+big('−80 triệu',RED,90)+txt('Số lạ kia không gọi được nữa.'))+who('f','sad',SH,H),
 'Kẻ gian đăng nhập và chuyển hết <b>80 triệu</b> đi. Với mật khẩu và OTP trong tay, hệ thống tưởng <b>đó chính là Thảo</b>.'))
S.append(pg(5,left(ttl('Lỡ cung cấp rồi? Làm ngay:')+kv([('Gọi tổng đài xin khóa','1','a'),('Đổi mật khẩu, báo ngân hàng','2','b'),('Lưu bằng chứng, báo công an','3','d')]))+mascot('"OTP là chìa<br>khóa nhà. Đừng<br>đưa cho ai."',50),
 'Biết tên hay số điện thoại của bạn <b>không chứng minh được</b> họ là nhân viên thật. Nghi ngờ thì <b>cúp máy, tự gọi lại</b> số trên trang web chính thức.'))
S.append(final(head,foot,f'OTP LÀ<br>{r("CHÌA KHÓA")}<br>TÀI KHOẢN','Khi có người lạ gọi “hỗ trợ”, F0 nên nhớ:',['Không đọc OTP, mật khẩu cho bất kỳ ai','Không bấm link lạ, tự gõ địa chỉ trang web','Cúp máy, gọi lại tổng đài chính thức','Bị giục “làm ngay” là dấu hiệu đáng ngờ'],RED,'Gửi cho bố mẹ, bạn bè<br>để cùng cảnh giác 🔐'))
EPS['tap28']=S

# ---------- TẬP 29: QUÊN QUYỀN MUA (Hà) ----------
head,foot,pg=ep('CHUYỆN F0 · TẬP 29'); S=[]; SH='#7C3AED'
S.append(cover(head,foot,f'BỎ QUA 1<br>TIN NHẮN,<br>TÀI SẢN BAY<br>{r("10 TRIỆU")}',person('f','shock',1.55,SH),card('🔔 Tin chưa đọc','Quyền mua','Đã hết hạn nộp tiền',RED)))
S.append(pg(2,left(ttl('🔔 Thông báo quyền mua')+kv([('Đang giữ','1.000 cp','a'),('Giá hiện tại','30.000đ','a'),('Được mua thêm (1:1)','1.000 cp','b'),('Giá mua ưu đãi','10.000đ','d')]))+who('f','happy',SH)+bub('"Chắc tin<br>quảng cáo,<br>để sau!"','right:40px;top:60px',w=290),
 'Hà giữ <b>1.000 cổ phiếu</b> giá 30.000đ. Công ty phát hành thêm, cho cổ đông <b>mua 1.000 cổ phiếu mới giá 10.000đ</b>. Hà lướt qua tin nhắn.'))
S.append(pg(3,left(ttl('Giá điều chỉnh ngày GDKHQ')+kv([('(30.000đ + 10.000đ) ÷ 2','','a'),('Giá tham chiếu mới','20.000đ','d')])+txt('1.000 cp của Hà:<br>30 triệu → 20 triệu.'))+who('f','shock',SH),
 'Vì có thêm cổ phiếu giá rẻ, giá tham chiếu được điều chỉnh về <b>20.000đ</b>. Hà hoảng: "Sao tự nhiên <b>giảm hẳn 10.000đ</b>?"'))
S.append(pg(4,left(ttl('Cùng 1.000 cp, hai kết quả')+kv([('Nộp tiền: 2.000 cp','40 triệu','a'),('Trừ 10 triệu đã nộp','30 triệu','b'),('Không nộp: 1.000 cp','20 triệu','d')])+big('−10 triệu',RED,86))+who('f','sad',SH),
 'Nếu thực hiện quyền, tài sản của Hà <b>gần như giữ nguyên</b>. Bỏ quên đến hết hạn, quyền mất giá trị, Hà <b>thiệt khoảng 10 triệu</b>.'))
S.append(pg(5,left(ttl('Khi công ty phát hành thêm:')+kv([('Nộp tiền mua thêm','①','a'),('Bán quyền (nếu được phép)','②','b'),('Bán cp trước ngày GDKHQ','③','d')]))+mascot('"Lựa chọn tệ nhất<br>là không biết<br>mình có quyền."',50),
 'Quyền mua <b>không bắt buộc</b>. Hãy xem công ty huy động tiền để làm gì rồi quyết định. Nhưng phải quyết định <b>trước khi hết hạn</b>.'))
S.append(final(head,foot,f'ĐỪNG ĐỂ<br>{p_("QUYỀN MUA")}<br>HẾT HẠN','Khi công ty phát hành thêm, F0 nên nhớ:',['Đọc mọi thông báo từ công ty chứng khoán','Ghi lại hạn nộp tiền và hạn chuyển nhượng','Xem công ty dùng tiền huy động làm gì','Giá giảm ngày GDKHQ là do điều chỉnh'],PUR,'Gửi cho người bạn hay<br>bỏ qua thông báo 🔔'))
EPS['tap29']=S

# ---------- TẬP 30: VAY APP (Khoa) ----------
head,foot,pg=ep('CHUYỆN F0 · TẬP 30'); S=[]; SH='#B45309'
S.append(cover(head,foot,f'VAY APP MUA<br>CỔ PHIẾU: {g_("LÃI 5%")}<br>MÀ VẪN<br>{r("MẤT TIỀN")}',person('m','shock',1.55,SH),card('💸 Sau 3 tháng','−2 triệu','Cổ phiếu vẫn tăng 5%',RED)))
S.append(pg(2,left(ttl('Khoản vay của Khoa')+kv([('Số tiền vay','50 triệu','a'),('Lãi suất','3%/tháng','b'),('Tiền lãi mỗi tháng','1,5 triệu','d')]))+who('m','excited',SH)+bub('"Cổ phiếu<br>tăng là dư<br>trả lãi!"','right:40px;top:60px',w=290),
 'Khoa không có sẵn tiền nên <b>vay 50 triệu qua app</b>, lãi <b>3%/tháng</b>, gốc trả sau 3 tháng. "Chỉ 3% thôi, cổ phiếu tăng một phiên là đủ."'))
S.append(pg(3,left(ttl('Sau 3 tháng')+kv([('Cổ phiếu tăng 5%','+2,5 triệu','b'),('Lãi vay 3 × 1,5 triệu','−4,5 triệu','a'),('Kết quả','−2 triệu','d')])+txt('Chưa tính phí mua bán.'))+who('m','shock',SH),
 'Cổ phiếu tăng <b>5%</b>, Khoa đoán đúng hướng. Nhưng lãi vay đã ăn mất <b>4,5 triệu</b>. Đúng hướng mà vẫn <b>mất 2 triệu</b>.'))
S.append(pg(4,left(ttl('Nếu cổ phiếu giảm 20%?')+kv([('Cổ phiếu lỗ','−10 triệu','a'),('Lãi vay 3 tháng','−4,5 triệu','b'),('Tổng thiệt hại','−14,5 triệu','d')])+txt('Vẫn phải trả đủ 50 triệu gốc.'))+who('m','sad',SH),
 'Còn nếu giá giảm 20%, Khoa mất <b>14,5 triệu</b> và <b>vẫn nợ đủ 50 triệu gốc</b>. Cổ phiếu có thể giảm, còn khoản nợ thì không.'))
S.append(pg(5,left(ttl('Lãi 3%/tháng nghĩa là:')+kv([('Một năm trả lãi','36%','d'),('3 tháng phải lãi hơn','9%','b')])+txt('Chỉ để không bị lỗ.',32))+mascot('"Đầu tư bằng tiền<br>nhàn rỗi, không<br>phải tiền đi vay."',50),
 'Con số "3%" nghe nhỏ vì tính <b>theo tháng</b>. Quy ra năm là <b>36%</b>, một mức mà rất ít nhà đầu tư đạt được đều đặn.'))
S.append(final(head,foot,f'CỔ PHIẾU<br>CÓ THỂ GIẢM,<br>{r("NỢ THÌ KHÔNG")}','Trước khi vay tiền để đầu tư, F0 nên nhớ:',['Đổi lãi suất tháng ra năm để thấy rõ','Lãi vay phải trả dù cổ phiếu tăng hay giảm','Áp lực trả nợ dễ khiến bạn bán sai lúc','Chỉ đầu tư bằng tiền nhàn rỗi'],RED,'Gửi cho người bạn định<br>“vay tạm để đánh” 💸'))
EPS['tap30']=S

# ---------- TẬP 31: MỞ APP 60 LẦN/NGÀY (Vy) ----------
head,foot,pg=ep('CHUYỆN F0 · TẬP 31'); S=[]; SH='#15803D'
S.append(cover(head,foot,f'MỞ APP {p_("60 LẦN")}<br>MỘT NGÀY,<br>TÔI BÁN ĐÚNG<br>{r("ĐÁY PHIÊN")}',person('f','shock',1.55,SH,H),card('📱 Hôm nay','60 lần','Mở app chứng khoán',PUR)))
S.append(pg(2,left(ttl('Một ngày của Vy')+kv([('9h15 · Vừa mở cửa','👀','a'),('10h00 · Đang họp','👀','a'),('11h00 · Đi lấy nước','👀','b'),('13h30 · Đang làm báo cáo','👀','d')]))+who('f','neutral',SH,H)+bub('"Xem một<br>chút thôi<br>mà..."','right:40px;top:60px',w=280),
 'Vy mua <b>2.000 cổ phiếu V</b> giá 25.000đ, định giữ <b>1 năm</b>. Nhưng từ hôm đó, Vy mở app khoảng <b>60 lần mỗi ngày</b>.'))
S.append(pg(3,left(line('20,90 120,130 220,220 300,300 400,170 490,80',dot(20,90,ORG,'25.000',55)+dot(300,300,RED,'Vy bán 23.500',345)+dot(490,80,GRN,'25.200',45)),60,520)+who('f','shock',SH,H),
 'Một buổi sáng, giá rơi về <b>23.500đ (−6%)</b>. Tim đập nhanh, Vy bán hết. Đến cuối phiên, giá đóng cửa ở <b>25.200đ</b>.'))
S.append(pg(4,left(ttl('2.000 cổ phiếu, cuối phiên:')+kv([('Nếu không mở app','+400.000đ','b'),('Vì đã bán ở 23.500đ','−3 triệu','d')])+txt('Doanh nghiệp không có tin gì mới. Chỉ có cảm xúc là thay đổi.'))+who('f','sad',SH,H),
 'Vy mất <b>3 triệu</b> không phải vì doanh nghiệp xấu đi, mà vì <b>một nhịp rung trong ngày</b>. Kế hoạch 1 năm kết thúc sau vài giờ.'))
S.append(pg(5,left(ttl('Vy đổi cách theo dõi:')+kv([('Tắt thông báo giá từng phút','✓','a'),('Chỉ xem sau giờ đóng cửa','✓','b'),('Viết sẵn điều kiện để bán','✓','d')]))+mascot('"Định giữ 1 năm<br>thì đừng nhìn<br>từng phút."',50),
 'Giá có thể hồi như hôm đó, cũng <b>có thể giảm tiếp</b>. Điều quan trọng là bán <b>theo điều kiện đã đặt trước</b>, không theo nhịp tim.'))
S.append(final(head,foot,f'NHÌN ÍT HƠN,<br>{p_("NGHĨ KỸ")}<br>HƠN','Để bớt bị bảng điện chi phối, F0 nên nhớ:',['Tần suất xem nên khớp với thời gian nắm giữ','Tắt thông báo giá không cần thiết','Viết điều kiện bán trước khi mua','Muốn bán gấp? Đọc lại lý do mua trước'],PUR,'Gửi cho người bạn hay<br>“liếc bảng điện” 👀'))
EPS['tap31']=S

# ---------- TẬP 32: THÍCH SẢN PHẨM (Quân) ----------
head,foot,pg=ep('CHUYỆN F0 · TẬP 32'); S=[]; SH='#1D4ED8'
S.append(cover(head,foot,f'CÔNG TY {g_("TỐT")},<br>LÃI VẪN TĂNG,<br>SAO TÔI {r("LỖ 45%")}?',person('m','shock',1.55,SH),card('☕ Công ty Quân mê','80.000đ','Một năm sau: 44.000đ',RED)))
S.append(pg(2,left(ttl('Quân nghĩ:')+kv([('Uống cà phê ở đây mỗi ngày','❤️','a'),('Quán lúc nào cũng đông','❤️','b'),('Vậy phải mua cổ phiếu!','🛒','d')]))+who('m','excited',SH)+bub('"Công ty tốt<br>thì giá nào<br>cũng mua!"','right:40px;top:60px',w=300),
 'Quân mê chuỗi cà phê Q nên mua cổ phiếu công ty này, giá <b>80.000đ</b>, hết <b>50 triệu</b>. Quân không xem định giá.'))
S.append(pg(3,left(ttl('Lúc Quân mua')+kv([('Giá cổ phiếu','80.000đ','a'),('Lợi nhuận mỗi cp (EPS)','2.000đ','b'),('P/E = 80.000 ÷ 2.000','40 lần','d')])+txt('Giá đã tính sẵn nhiều năm tăng trưởng mạnh.'))+who('m','neutral',SH),
 'Với P/E <b>40 lần</b>, thị trường đang trả giá cho kỳ vọng công ty <b>tăng trưởng rất nhanh</b>. Chỉ cần chậm hơn kỳ vọng là giá dễ giảm mạnh.'))
S.append(pg(4,left(ttl('Một năm sau')+kv([('EPS tăng 10%','2.200đ','b'),('P/E hạ về','20 lần','a'),('Giá = 2.200 × 20','44.000đ','d')])+big('−45%',RED,96)+txt('50 triệu còn 27,5 triệu.'))+who('m','sad',SH),
 'Công ty vẫn lãi thêm <b>10%</b>, nhưng thấp hơn kỳ vọng. P/E từ 40 hạ về 20, giá còn <b>44.000đ</b>. Công ty tốt, Quân vẫn <b>lỗ 45%</b>.'))
S.append(pg(5,left(ttl('Công ty tốt, cần hỏi thêm:')+kv([('P/E so với quá khứ?','?','a'),('P/E so với cùng ngành?','?','b'),('Giá đang kỳ vọng điều gì?','?','d')]))+mascot('"Công ty tốt và<br>khoản đầu tư tốt<br>là hai chuyện<br>khác nhau."',45),
 'Thích sản phẩm là <b>điểm khởi đầu tốt để tìm hiểu</b>, chưa phải lý do đủ để mua. Mức giá bạn trả <b>quan trọng không kém</b> chất lượng công ty.'))
S.append(final(head,foot,f'CÔNG TY TỐT<br>{r("CHƯA CHẮC")}<br>GIÁ TỐT','Trước khi mua công ty mình thích, F0 nên nhớ:',['Thích sản phẩm khác với hiểu doanh nghiệp','Xem P/E so với quá khứ và cùng ngành','P/E cao nghĩa là kỳ vọng đang cao','Lãi tăng, giá vẫn có thể giảm'],RED,'Gửi cho người bạn hay mua<br>vì “công ty này xịn” ☕'))
EPS['tap32']=S

# ---------- TẬP 33: KHOE LÃI (Đạt) ----------
head,foot,pg=ep('CHUYỆN F0 · TẬP 33'); S=[]; SH='#B91C1C'
S.append(cover(head,foot,f'KHOE {g_("LÃI 30%")},<br>CỘNG HẾT LẠI<br>THÌ ĐANG {r("LỖ")}',person('m','cool',1.55,SH),card('📸 Ảnh Đạt đăng','+30%','Chỉ 1 trong 5 mã',GRN)))
S.append(pg(2,left(ttl('📸 Bài đăng của Đạt')+kv([('Mã A: vốn 50 triệu','+15 triệu','b')])+big('+30%',GRN,110)+txt('"Chốt lời đẹp! Ai hỏi nhận dạy nhé 😎"',32))+who('m','cool',SH)+bub('"Mình có<br>năng khiếu<br>thật!"','right:40px;top:60px',w=290),
 'Đạt chốt lời mã A, <b>lãi 15 triệu (+30%)</b>, chụp màn hình đăng ngay. Bạn bè vào khen, Đạt tin mình <b>có năng khiếu</b>.'))
S.append(pg(3,left(ttl('4 mã còn lại (vốn 50 triệu/mã)')+kv([('Mã B','−6 triệu','a'),('Mã C','−9 triệu','a'),('Mã D','−4 triệu','a'),('Mã E','−8 triệu','a'),('Tổng đang lỗ','−27 triệu','d')]))+who('m','shock',SH),
 'Nhưng Đạt không nhắc đến <b>4 mã còn lại</b>. "Chưa bán là chưa lỗ." Cộng lại, 4 mã này đang lỗ <b>27 triệu</b>.'))
S.append(pg(4,left(ttl('Cả tài khoản 250 triệu')+kv([('Lãi đã chốt','+15 triệu','b'),('Lỗ đang giữ','−27 triệu','a'),('Kết quả thật','−12 triệu','d')])+big('−4,8%',RED,96))+who('m','sad',SH),
 'Tính đủ cả 5 mã, Đạt đang <b>lỗ 12 triệu (−4,8%)</b>. Lãi 30% là thật, nhưng chỉ là <b>một góc của bức tranh</b>.'))
S.append(pg(5,left(ttl('Tính kết quả thật, gồm:')+kv([('Cả mã đã bán lẫn đang giữ','✓','a'),('Trừ phí, thuế, lãi vay','✓','b'),('So với VN-Index cùng kỳ','✓','d')]))+mascot('"Ảnh khoe lãi<br>không bao giờ kể<br>hết câu chuyện."',50),
 'Điều này đúng cả khi bạn xem <b>ảnh khoe lãi của người khác</b>. Bạn chỉ thấy lệnh thắng, không thấy <b>những lệnh họ không đăng</b>.'))
S.append(final(head,foot,f'TÍNH CẢ<br>{r("LỆNH LỖ")}<br>MỚI LÀ THẬT','Khi nhìn vào kết quả đầu tư, F0 nên nhớ:',['Tính trên toàn bộ tài khoản, không chỉ 1 mã','Lỗ chưa bán vẫn là lỗ trên tài sản','So với VN-Index để biết mình ở đâu','Đừng vội tin ảnh chụp màn hình lãi'],RED,'Gửi cho người bạn hay<br>khoe ảnh lãi 📸'))
EPS['tap33']=S
exec(_main)
