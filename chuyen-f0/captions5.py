# Caption + alt cho Chuyện F0 tập 34–40 (Claude tự soạn 23/12/2026, OPS.md §5.5). Chạy: python3 chuyen-f0/captions5.py -> thêm vào queue.json, status "pending", ngày 26/12/2026–01/01/2027.
import json, os, datetime, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from captions3 import ig, fb
HERE=os.path.dirname(os.path.abspath(__file__))
T='#chungkhoan #F0 {} #kienthucdautu #marketpulse'
E=[
dict(tap=34,title='Cổ tức 20%, tiền về tài khoản chỉ 2,5%',
 ig=['Linh đọc tin công ty L trả cổ tức 20%. Giá đang 80.000đ, Linh mua 1.000 cổ phiếu, hết 80 triệu, chờ nhận 16 triệu.',
     'Nhưng ở Việt Nam, tỷ lệ cổ tức thường công bố theo % mệnh giá 10.000đ. Cổ tức 20% nghĩa là 2.000đ mỗi cổ phiếu. 1.000 cổ phiếu chỉ nhận khoảng 2 triệu (trước thuế).',
     'So với giá Linh trả: 2.000 ÷ 80.000 = 2,5%, không phải 20%. Cùng cổ tức 2.000đ, mua giá 20.000đ là 10%, mua giá 80.000đ chỉ 2,5%.'],
 fb=['Linh đọc tin công ty L trả cổ tức tiền mặt 20%. Giá cổ phiếu đang 80.000đ. "20% của 80 triệu là 16 triệu!" Linh mua 1.000 cổ phiếu, hết 80 triệu, chờ ngày nhận tiền.',
     'Ở Việt Nam, tỷ lệ cổ tức thường được công bố theo % mệnh giá, mà mệnh giá mỗi cổ phiếu là 10.000đ. Cổ tức 20% nghĩa là 20% × 10.000đ = 2.000đ mỗi cổ phiếu, dù giá thị trường đang là bao nhiêu. 1.000 cổ phiếu của Linh nhận khoảng 2 triệu (trước thuế), không phải 16 triệu.',
     'Muốn biết cổ tức cao hay thấp, hãy tính tỷ suất cổ tức: cổ tức tiền mỗi cổ phiếu chia cho giá bạn mua. Với Linh là 2.000 ÷ 80.000 = 2,5%. Cùng mức cổ tức đó, ai mua ở giá 20.000đ thì tỷ suất là 10%.'],
 lh='💰 Khi đọc tin chia cổ tức',L=['% cổ tức thường tính trên mệnh giá 10.000đ','Đổi ra số đồng nhận được mỗi cổ phiếu','Chia cho giá mua để ra tỷ suất thật','Ngày GDKHQ giá được điều chỉnh giảm'],
 share='người bạn mê "cổ tức khủng"',q='Trước đây bạn có nghĩ cổ tức 20% là lãi 20% trên tiền mình bỏ ra không?',tags=T.format('#cotuc #tysuatcotuc'),
 alt=['Chuyện F0 tập 34: Cổ tức 20%, tiền về tài khoản chỉ 2,5%','Công ty L công bố cổ tức 20%, Linh mua 1.000 cổ phiếu giá 80.000 đồng','20% tính trên mệnh giá 10.000 đồng là 2.000 đồng mỗi cổ phiếu, tổng 2 triệu','2.000 chia 80.000 bằng 2,5% trên giá Linh mua','Tỷ suất cổ tức bằng cổ tức tiền chia giá thị trường','Cổ tức 20% chưa chắc là 20%']),
dict(tap=35,title='Lãi 20%, tôi tưởng hơn gửi tiết kiệm',
 ig=['Bảo mua cổ phiếu 100 triệu, giữ 4 năm, giờ thành 120 triệu. "Lãi 20%, hơn hẳn gửi ngân hàng."',
     'Nhưng 20% trong 4 năm chỉ tương đương khoảng 4,7% mỗi năm (tính lãi kép). Con số lãi chưa nói lên điều gì nếu không kèm thời gian.',
     'Giả sử gửi tiết kiệm 5%/năm, lãi nhập gốc, sau 4 năm 100 triệu thành khoảng 121,6 triệu, nhỉnh hơn cổ phiếu của Bảo, mà rủi ro thấp hơn nhiều.'],
 fb=['Bảo mua cổ phiếu 100 triệu, giữ 4 năm, giờ tài khoản là 120 triệu. Bảo khoe với cả nhà: "Lãi 20%, gấp mấy lần gửi tiết kiệm!"',
     'Nhưng lãi 20% trong 1 năm khác hẳn lãi 20% trong 4 năm. Quy ra mỗi năm theo lãi kép: 1,2 mũ 1/4, trừ 1, được khoảng 4,7%/năm. Giả sử gửi tiết kiệm 5%/năm, lãi nhập gốc, 100 triệu sẽ thành 105 triệu, 110,3 triệu, 115,8 triệu rồi khoảng 121,6 triệu sau 4 năm, nhỉnh hơn cổ phiếu của Bảo.',
     'Ví dụ này chưa tính cổ tức, phí và thuế, và mức 5% chỉ là giả định để so sánh. Điều quan trọng là so cùng đơn vị %/năm, và nhớ rằng khoản đầu tư rủi ro hơn cần mang lại lợi nhuận cao hơn mới đáng.'],
 lh='📈 Khi đánh giá hiệu quả đầu tư',L=['Luôn quy lợi nhuận ra %/năm','Tính cả cổ tức, phí và thuế','So với tiết kiệm và VN-Index cùng kỳ','Rủi ro cao hơn cần lãi cao hơn'],
 share='người bạn hay khoe "lãi 20%"',q='Bạn đã từng quy lợi nhuận đầu tư của mình ra %/năm chưa?',tags=T.format('#laikep #hieuquadautu'),
 alt=['Chuyện F0 tập 35: Lãi 20%, tôi tưởng hơn gửi tiết kiệm','Bảo bỏ 100 triệu, sau 4 năm thành 120 triệu, lãi 20%','20% trong 4 năm chỉ khoảng 4,7% mỗi năm','Giả sử tiết kiệm 5%/năm lãi nhập gốc, sau 4 năm được khoảng 121,6 triệu','Cách tính %/năm: giá trị cuối chia vốn, mũ 1 chia số năm, trừ 1','Lãi bao nhiêu, trong bao lâu?']),
dict(tap=36,title='Lợi nhuận tăng 300%, năm sau về đất',
 ig=['Trang thấy công ty S báo lợi nhuận 200 tỷ, gấp 4 năm trước (+300%). Trang mua 2.000 cổ phiếu giá 30.000đ, hết 60 triệu.',
     'Mở báo cáo ra mới thấy: 150 tỷ là lãi bán một lô đất, chỉ có một lần. Lợi nhuận từ kinh doanh chính vẫn là 50 tỷ, giống hệt năm trước.',
     'Năm sau không còn đất để bán, lợi nhuận giảm 75% về 50 tỷ. Giá cổ phiếu còn 21.000đ, 60 triệu của Trang còn 42 triệu.'],
 fb=['Trang thấy công ty S báo lợi nhuận năm nay 200 tỷ, năm trước chỉ 50 tỷ, tăng 300%. "Lãi gấp 4, mua ngay kẻo lỡ!" Trang mua 2.000 cổ phiếu giá 30.000đ, hết 60 triệu.',
     'Nhưng trong 200 tỷ đó có 150 tỷ là lãi từ việc bán một lô đất, chỉ xảy ra một lần. Lợi nhuận từ kinh doanh chính vẫn là 50 tỷ, không tăng đồng nào. Năm sau không còn đất để bán, lợi nhuận về lại 50 tỷ, giảm 75%. Giá cổ phiếu từ 30.000đ còn 21.000đ (−30%), Trang mất 18 triệu.',
     'Bán tài sản, hoàn nhập dự phòng, lãi tỷ giá... có thể làm lợi nhuận tăng vọt trong một kỳ. Khi thấy lãi tăng mạnh, hãy hỏi: lãi đến từ đâu, năm sau có lặp lại không, và kinh doanh chính có thật sự tăng không.'],
 lh='🏭 Khi thấy lợi nhuận tăng đột biến',L=['Đọc thuyết minh, đừng chỉ đọc tiêu đề','Tách lãi bất thường khỏi lãi kinh doanh','Lãi một lần không lặp lại năm sau','So lợi nhuận nhiều năm, không chỉ 1 năm'],
 share='người bạn hay mua theo tin "lãi khủng"',q='Bạn thường đọc đến phần nào của báo cáo tài chính trước khi mua?',tags=T.format('#baocaotaichinh #loinhuan'),
 alt=['Chuyện F0 tập 36: Lợi nhuận tăng 300%, năm sau về đất','Công ty S lãi 200 tỷ, năm trước 50 tỷ, tăng 300%','Trong 200 tỷ có 150 tỷ lãi bán đất, kinh doanh chính vẫn 50 tỷ','Năm sau lợi nhuận về 50 tỷ, giá còn 21.000 đồng, giảm 30%','Câu hỏi khi lãi tăng mạnh: lãi từ đâu, có lặp lại không','Xem lãi từ đâu ra trước khi mua']),
dict(tap=37,title='Doanh thu vẫn tăng, sao lãi giảm 45%?',
 ig=['Hưng thấy công ty N doanh thu tăng đều nên mua 50 triệu cổ phiếu. Hưng không để ý công ty đang vay nợ 1.000 tỷ.',
     'Năm 1, công ty làm ra 120 tỷ trước lãi vay, trả 80 tỷ tiền lãi (8%), còn 40 tỷ lợi nhuận trước thuế.',
     'Năm 2, kinh doanh tốt hơn 10%, lên 132 tỷ. Nhưng lãi suất tăng lên 11%, tiền lãi vay thành 110 tỷ. Lợi nhuận trước thuế còn 22 tỷ, giảm 45%.'],
 fb=['Hưng thấy công ty N doanh thu tăng đều, từ 1.000 tỷ lên 1.100 tỷ, nên mua 50 triệu cổ phiếu. "Bán ngày càng nhiều, chắc ăn!" Hưng không để ý công ty đang vay nợ 1.000 tỷ.',
     'Năm 1, công ty làm ra 120 tỷ trước lãi vay. Với lãi suất 8%, tiền lãi là 80 tỷ, lợi nhuận trước thuế còn 40 tỷ. Năm 2, kinh doanh tốt hơn 10%, lên 132 tỷ. Nhưng lãi suất tăng lên 11%, tiền lãi vay thành 110 tỷ, lợi nhuận trước thuế chỉ còn 22 tỷ, giảm 45%. Giá cổ phiếu giảm theo.',
     'Vay nợ giúp công ty lớn nhanh khi thuận lợi, nhưng làm lợi nhuận rất nhạy với lãi suất. Lợi nhuận trước lãi vay của N từ gấp 1,5 lần tiền lãi chỉ còn gấp 1,2 lần. Đó là con số đáng xem, không kém doanh thu.'],
 lh='🏗️ Trước khi mua công ty vay nhiều',L=['Xem tổng nợ vay so với vốn chủ','So chi phí lãi vay với lợi nhuận','Lãi suất tăng, công ty nợ nhiều chịu trước','Đọc cả bảng cân đối, không chỉ doanh thu'],
 share='người bạn chỉ nhìn doanh thu',q='Bạn có xem nợ vay của công ty trước khi mua cổ phiếu không?',tags=T.format('#novay #laisuat'),
 alt=['Chuyện F0 tập 37: Doanh thu vẫn tăng, sao lãi giảm 45%?','Doanh thu công ty N tăng 10%, từ 1.000 lên 1.100 tỷ','Năm 1: lãi trước lãi vay 120 tỷ, trả lãi 80 tỷ, còn 40 tỷ','Năm 2: lãi suất 11%, trả lãi 110 tỷ, lợi nhuận còn 22 tỷ, giảm 45%','Xem nợ vay so với vốn chủ và khả năng trả lãi','Doanh thu tăng chưa đủ để yên tâm']),
dict(tap=38,title='Tôi chỉ đọc tin tốt về mã mình đang giữ',
 ig=['Ngọc mua 100 triệu mã R rồi vào nhóm "Cổ đông R", nơi ai cũng đang giữ R. Tin tốt thì Ngọc thích, tin xấu thì lướt qua.',
     'Lợi nhuận quý giảm 40%, hàng tồn kho tăng mạnh, lãnh đạo bán bớt cổ phiếu. Mỗi tin xấu, Ngọc lại tìm được lý do để không tin.',
     'Sáu tháng sau, mã R giảm 35%, 100 triệu còn 65 triệu. Tin xấu đã có từ sớm, chỉ là Ngọc không muốn nhìn thấy.'],
 fb=['Ngọc mua 100 triệu mã R rồi vào nhóm "Cổ đông R". Ở đó ai cũng đang giữ R: "Sắp có hợp đồng lớn", "Giá này là quá rẻ", "Ai bán giờ sẽ hối hận". Ngọc đọc tin tốt thì thích, tin xấu thì lướt qua.',
     'Lợi nhuận quý giảm 40%, hàng tồn kho tăng mạnh, lãnh đạo bán bớt cổ phiếu. Mỗi tin xấu, Ngọc lại tìm được lý do để không tin, nhóm cũng nói vậy. Sáu tháng sau, mã R giảm 35%, 100 triệu còn 65 triệu. Những tin xấu ấy đều là thật.',
     'Ai cũng thích nghe điều khớp với suy nghĩ của mình. Nhưng khi đã cầm cổ phiếu, tin xấu mới là tin cần đọc kỹ nhất: kiểm chứng nó, đừng gạt bỏ nó. Thử đọc ít nhất một ý kiến ngược và tự hỏi: mình có thể sai ở đâu?'],
 lh='🙈 Để không tự bịt mắt mình',L=['Nhóm toàn người cùng giữ dễ thiên lệch','Tìm cả lý do để không mua','Tin xấu cần kiểm chứng, không phải gạt bỏ','Viết điều kiện bán trước khi mua'],
 share='người bạn chỉ nghe tin tốt',q='Lần gần nhất bạn đọc một ý kiến ngược về mã mình đang giữ là khi nào?',tags=T.format('#tamlydautu #thienkien'),
 alt=['Chuyện F0 tập 38: Tôi chỉ đọc tin tốt về mã mình đang giữ','Bảng tin của Ngọc toàn tin tốt, tin lợi nhuận giảm bị bỏ qua','Những tin bị lướt qua: lợi nhuận giảm 40%, tồn kho tăng, lãnh đạo bán cổ phiếu','Sau 6 tháng 100 triệu còn 65 triệu, giảm 35%','Thói quen mới: đọc ý kiến ngược, tự hỏi mình sai ở đâu','Đọc cả tin xấu về mã mình giữ']),
dict(tap=39,title='Khối ngoại mua, tôi mua theo, họ bán trước',
 ig=['Tâm thấy khối ngoại mua ròng mã F 5 phiên liền. "Họ có đội phân tích, chắc biết điều gì đó." Tâm mua 2.000 cổ phiếu giá 40.000đ, hết 80 triệu.',
     '"Khối ngoại" là nhiều nhà đầu tư khác nhau gộp lại: quỹ dài hạn, quỹ ETF mua theo chỉ số, cá nhân nước ngoài. Mỗi bên một lý do, một thời hạn.',
     'Ba tuần sau, khối ngoại chuyển sang bán ròng, giá về 34.000đ. 80 triệu của Tâm còn 68 triệu (−15%).'],
 fb=['Tâm thấy khối ngoại mua ròng mã F 5 phiên liền. "Họ có đội phân tích, chắc biết điều gì đó." Tâm mua 2.000 cổ phiếu giá 40.000đ, hết 80 triệu.',
     '"Khối ngoại" không phải một người. Đó là nhiều nhà đầu tư khác nhau gộp lại: quỹ đầu tư dài hạn, quỹ ETF mua theo chỉ số, nhà đầu tư cá nhân nước ngoài. Có bên mua vì cơ cấu danh mục, có bên mua ngắn hạn. Ba tuần sau, khối ngoại chuyển sang bán ròng, giá mã F về 34.000đ, Tâm lỗ 12 triệu (−15%).',
     'Dữ liệu mua ròng là chuyện đã xảy ra, không phải dự báo. Khối ngoại cũng có lúc sai, và họ có mục tiêu, thời hạn khác bạn. Dòng tiền ngoại có thể giúp bạn biết thị trường đang ra sao hoặc gợi ý mã để tự tìm hiểu, nhưng không thay được lý do mua của chính bạn.'],
 lh='🌏 Khi nhìn dòng tiền khối ngoại',L=['Khối ngoại gồm nhiều bên, nhiều lý do','Mua ròng hôm qua không hứa giá ngày mai','Họ không báo trước khi bán','Vẫn cần lý do mua của riêng mình'],
 share='người bạn hay "đu" khối ngoại',q='Bạn có hay xem khối ngoại mua bán gì trước khi đặt lệnh không?',tags=T.format('#khoingoai #dongtien'),
 alt=['Chuyện F0 tập 39: Khối ngoại mua, tôi mua theo, họ bán trước','Khối ngoại mua ròng mã F 5 phiên, Tâm mua 2.000 cổ phiếu giá 40.000 đồng','Khối ngoại gồm quỹ dài hạn, quỹ ETF, cá nhân nước ngoài','Ba tuần sau khối ngoại bán ròng, giá 34.000 đồng, 80 triệu còn 68 triệu','Dòng tiền ngoại để tham khảo, không thay cho lý do mua','Đừng mua chỉ vì ai đó đã mua']),
dict(tap=40,title='Bán mã lãi, giữ mã lỗ: nhổ hoa, tưới cỏ',
 ig=['Thư muốn bán bớt một mã. Mã A lãi 20%, lợi nhuận quý đang tăng. Mã B lỗ 20%, lợi nhuận quý đang giảm. Bán B thì "đau", nên Thư bán A cho "chắc ăn".',
     'Thư thu về 60 triệu từ A và giữ B, đang có 40 triệu. Thư chọn theo lãi lỗ của mình, không theo tình hình công ty.',
     'Sáu tháng sau, A tăng thêm 15% (60 lên 69 triệu), B giảm thêm 15% (40 còn 34 triệu). Cách Thư làm có 94 triệu, nếu bán B giữ A sẽ có 109 triệu: kém 15 triệu.'],
 fb=['Thư có 2 mã, mỗi mã vốn 50 triệu, và muốn bán bớt một. Mã A đang lãi 20%, lợi nhuận quý tăng. Mã B đang lỗ 20%, lợi nhuận quý giảm. "Bán mã lãi cho chắc, mã lỗ chờ lên!" Thư bán A, thu 60 triệu, giữ B đang có 40 triệu.',
     'Sáu tháng sau, giá đi theo xu hướng kinh doanh: A tăng thêm 15% (60 lên 69 triệu), B giảm thêm 15% (40 còn 34 triệu). Cách Thư làm: 60 + 34 = 94 triệu. Nếu bán B, giữ A: 40 + 69 = 109 triệu. Thư kém 15 triệu.',
     'Kết quả có thể khác trong lần sau. Nhưng giá vốn của bạn không quyết định mã nào tốt, thị trường cũng không quan tâm đến nó. Trước khi chọn mã để bán, hãy hỏi: lý do mua còn đúng không, công ty đang tốt lên hay xấu đi, và nếu chưa có mã này, giờ mình có mua không?'],
 lh='🌷 Khi phải chọn mã để bán',L=['Giá vốn không quyết định mã nào tốt','Xem công ty đang tốt lên hay xấu đi','Hỏi: nếu chưa có, giờ có mua không?','Bán vì lý do, không vì cảm giác'],
 share='người bạn hay "chốt lời cho chắc"',q='Khi cần bán bớt, bạn thường bán mã đang lãi hay mã đang lỗ?',tags=T.format('#tamlydautu #quanlydanhmuc'),
 alt=['Chuyện F0 tập 40: Bán mã lãi, giữ mã lỗ: nhổ hoa, tưới cỏ','Mã A lãi 20%, lợi nhuận quý tăng; mã B lỗ 20%, lợi nhuận quý giảm','Thư bán A thu 60 triệu, giữ B đang có 40 triệu','6 tháng sau cách Thư làm có 94 triệu, nếu bán B giữ A có 109 triệu, kém 15 triệu','Câu hỏi trước khi bán: lý do mua còn đúng không, công ty tốt lên hay xấu đi','Đừng nhổ hoa để tưới cỏ dại']),
]
if __name__=='__main__':
    p=os.path.join(HERE,'queue.json'); q=json.load(open(p,encoding='utf-8'))
    have={int(x['tap']) for x in q['queue']}; d0=datetime.date(2026,12,26)
    for k,e in enumerate(E):
        assert len(e['alt'])==6
        n16=len(ig(e).encode('utf-16-le'))//2; assert n16<=2100
        if e['tap'] not in have: q['queue'].append({'tap':e['tap'],'date':str(d0+datetime.timedelta(days=k)),'status':'pending','alt':e['alt'],'ig':ig(e),'fb':fb(e)})
        print(e['tap'],d0+datetime.timedelta(days=k),'IG',n16,'FB',len(fb(e)))
    json.dump(q,open(p,'w',encoding='utf-8'),ensure_ascii=False,indent=2); open(p,'a').write('\n')
