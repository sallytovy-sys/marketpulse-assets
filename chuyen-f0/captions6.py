# Caption + alt cho Chuyện F0 tập 41–47 (Claude tự soạn 30/12/2026, OPS.md §5.5). Chạy: python3 chuyen-f0/captions6.py -> thêm vào queue.json, status "pending", ngày 02/01–08/01/2027.
import json, os, datetime, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from captions3 import ig, fb
HERE=os.path.dirname(os.path.abspath(__file__))
T='#chungkhoan #F0 {} #kienthucdautu #marketpulse'
E=[
dict(tap=41,title='Thắng 5 lệnh liền, tôi tưởng mình là thiên tài',
 ig=['Kiên có 100 triệu. Năm lệnh đầu, mỗi lệnh 20 triệu, lệnh nào cũng lãi khoảng 10%. Tài khoản lên 110 triệu. "Chọn mã nào cũng trúng!"',
     'Kiên không để ý: lúc đó cả thị trường đang tăng, hầu hết các mã đều lên, bạn bè Kiên cũng lãi. Và 5 lệnh là quá ít để biết mình giỏi hay chỉ gặp thời.',
     'Tự tin, Kiên dồn cả 110 triệu vào một mã. Mã giảm 25%, Kiên mất 27,5 triệu. Tài khoản còn 82,5 triệu, âm 17,5% so với vốn ban đầu. Một lệnh xóa sạch 5 lệnh thắng.'],
 fb=['Kiên có 100 triệu. Năm lệnh đầu tiên, mỗi lệnh 20 triệu, lệnh nào cũng lãi khoảng 10%. Tổng lãi 10 triệu, tài khoản lên 110 triệu. "Chọn mã nào cũng trúng, chắc mình có năng khiếu!"',
     'Kiên không để ý rằng lúc đó cả thị trường đang tăng, hầu hết các mã đều lên, bạn bè Kiên cũng lãi. Tự tin, Kiên dồn cả 110 triệu vào một mã cho "lãi to". Mã đó giảm 25%, Kiên mất 27,5 triệu. Tài khoản còn 82,5 triệu, âm 17,5% so với vốn ban đầu.',
     'Thắng khi cả thị trường cùng thắng chưa chứng minh được kỹ năng, và 5 lệnh là quá ít để kết luận. Đang thắng lại là lúc dễ tăng tiền mỗi lệnh nhất. Hãy so kết quả của mình với thị trường chung, và giữ quy mô lệnh như kế hoạch.'],
 lh='🏆 Khi đang thắng liên tiếp',L=['So lãi của mình với thị trường chung','Vài lệnh thắng chưa đủ để kết luận','Giữ quy mô lệnh như kế hoạch','Không để một lệnh xóa sạch thành quả'],
 share='người bạn đang "thắng mãi không thua"',q='Sau một chuỗi thắng, bạn có hay tăng tiền cho lệnh tiếp theo không?',tags=T.format('#tamlydautu #quanlyvon'),
 alt=['Chuyện F0 tập 41: Thắng 5 lệnh liền, tôi tưởng mình là thiên tài','Kiên thắng 5 lệnh, mỗi lệnh 20 triệu lãi 10%, tài khoản lên 110 triệu','Cùng lúc đó thị trường chung đang tăng, phần lớn các mã đều tăng','Lệnh thứ 6 dồn 110 triệu, mã giảm 25%, mất 27,5 triệu, còn 82,5 triệu','Câu hỏi trước khi tăng tiền: mình có lãi hơn thị trường không','Thắng vì tài hay vì sóng?']),
dict(tap=42,title='P/E chỉ 4, rẻ nhất ngành, sao vẫn giảm 40%?',
 ig=['Công ty thép T có P/E chỉ 4 lần: giá 20.000đ, năm nay giá thép cao nên mỗi cổ phiếu lãi 5.000đ. Hạnh mua 3.000 cổ phiếu, hết 60 triệu.',
     'Năm sau giá thép giảm, EPS của T chỉ còn 1.000đ (−80%). Giá cổ phiếu về 12.000đ, 60 triệu của Hạnh còn 36 triệu (−40%).',
     'Lạ là P/E lại tăng từ 4 lên 12 lần, vì lợi nhuận giảm nhanh hơn giá. Với ngành có chu kỳ, P/E rất thấp thường xuất hiện khi lãi đang ở đỉnh.'],
 fb=['Hạnh thấy công ty thép T có P/E chỉ 4 lần, thấp nhất ngành: giá 20.000đ, mỗi cổ phiếu lãi 5.000đ vì năm nay giá thép đang cao. "Rẻ thế này còn chờ gì!" Hạnh mua 3.000 cổ phiếu, hết 60 triệu.',
     'Thép là ngành có chu kỳ: giá bán lên thì lãi tăng vọt, giá bán xuống thì lãi giảm mạnh. Năm sau giá thép giảm, EPS của T chỉ còn 1.000đ, giảm 80%. Giá cổ phiếu về 12.000đ, Hạnh mất 24 triệu (−40%). Điều lạ là P/E lúc này lại là 12.000 ÷ 1.000 = 12 lần, gấp 3 lúc Hạnh mua.',
     'P/E được tính trên lợi nhuận của kỳ vừa qua. Với thép, phân bón, vận tải biển..., P/E rất thấp thường xuất hiện khi lãi đang ở đỉnh chu kỳ. Hãy nhìn lợi nhuận qua nhiều năm và giá sản phẩm, không chỉ một con số P/E.'],
 lh='🏭 Khi mua cổ phiếu ngành có chu kỳ',L=['P/E tính trên lãi của năm vừa qua','Lãi ngành chu kỳ lên xuống rất mạnh','P/E thấp có thể là lúc lãi ở đỉnh','Xem lợi nhuận qua nhiều năm'],
 share='người bạn mê "P/E rẻ nhất ngành"',q='Bạn có xem lợi nhuận nhiều năm trước khi tin vào một P/E thấp không?',tags=T.format('#PE #dinhgia'),
 alt=['Chuyện F0 tập 42: P/E chỉ 4, rẻ nhất ngành, sao vẫn giảm 40%?','Công ty thép T giá 20.000 đồng, EPS 5.000 đồng, P/E 4 lần','Năm sau giá thép giảm, EPS còn 1.000 đồng, lợi nhuận giảm 80%','Giá về 12.000 đồng, P/E thành 12 lần, 60 triệu còn 36 triệu','Với ngành có chu kỳ, xem lãi đang ở đỉnh hay đáy','P/E thấp chưa chắc là rẻ']),
dict(tap=43,title='Lãi tăng 20%, sao lãi mỗi cổ phiếu giảm 40%?',
 ig=['Phong giữ 10.000 cổ phiếu công ty P. Năm 2, P báo lợi nhuận 120 tỷ, tăng 20% so với 100 tỷ năm trước. Phong yên tâm, không đọc thêm.',
     'Trong năm, P phát hành thêm 100 triệu cổ phiếu cho nhà đầu tư khác, số cổ phiếu từ 100 triệu lên 200 triệu. Phong không mua thêm.',
     'Lãi trên mỗi cổ phiếu (EPS) từ 1.000đ còn 600đ, giảm 40%. Phần lãi ứng với 10.000 cổ phiếu của Phong từ 10 triệu còn 6 triệu.'],
 fb=['Phong giữ 10.000 cổ phiếu công ty P. Năm 2, P báo lợi nhuận 120 tỷ, tăng 20% so với 100 tỷ năm trước. "Lãi tăng đều, giữ chắc tay!" Phong yên tâm, không đọc thêm.',
     'Phong không để ý rằng trong năm, P đã phát hành thêm 100 triệu cổ phiếu cho nhà đầu tư khác để huy động vốn, số cổ phiếu từ 100 triệu lên 200 triệu. Lãi trên mỗi cổ phiếu (EPS) năm 1 là 100 tỷ ÷ 100 triệu = 1.000đ, năm 2 chỉ còn 120 tỷ ÷ 200 triệu = 600đ, giảm 40%. Phần lãi ứng với cổ phiếu của Phong từ 10 triệu còn 6 triệu.',
     'Phát hành thêm không xấu nếu tiền mới tạo ra đủ lợi nhuận. Nhưng cổ đông nhận phần lãi theo mỗi cổ phiếu mình giữ. Khi đọc tin lợi nhuận tăng, hãy xem thêm EPS và số cổ phiếu đang lưu hành.'],
 lh='🍰 Khi đọc tin lợi nhuận tăng',L=['Lợi nhuận tổng chưa đủ, hãy xem EPS','Theo dõi số cổ phiếu đang lưu hành','Phát hành thêm làm phần sở hữu nhỏ lại','Hỏi tiền huy động tạo ra lãi bao nhiêu'],
 share='người bạn chỉ nhìn lợi nhuận tổng',q='Bạn thường xem lợi nhuận tổng hay EPS khi đọc báo cáo?',tags=T.format('#EPS #phathanhthem'),
 alt=['Chuyện F0 tập 43: Lãi tăng 20%, sao lãi mỗi cổ phiếu giảm 40%?','Lợi nhuận công ty P tăng từ 100 tỷ lên 120 tỷ, tăng 20%','Công ty phát hành thêm 100 triệu cổ phiếu, tổng thành 200 triệu','EPS giảm từ 1.000 đồng còn 600 đồng, phần lãi của Phong từ 10 triệu còn 6 triệu','Khi lãi tổng tăng, xem thêm EPS và số cổ phiếu','Xem lãi trên mỗi cổ phiếu']),
dict(tap=44,title='Tôi giữ 25 mã, không nhớ nổi vì sao mua',
 ig=['Thảo có 100 triệu, rải vào 25 mã, mỗi mã khoảng 4 triệu. Ai nhắc mã nào, Thảo mua một ít mã đó. "Nhiều mã là an toàn rồi!"',
     'Một mã tăng 50%: khoản 4 triệu thành 6 triệu, cả tài khoản chỉ tăng 2%. Mã tốt nhất cũng không tạo khác biệt.',
     'Mỗi năm có 25 × 4 = 100 báo cáo quý cần đọc. Thảo không đọc nổi, nên có mã giảm 30% mà không biết vì sao.'],
 fb=['Thảo có 100 triệu, rải vào 25 mã, mỗi mã khoảng 4 triệu. Mã nào bạn rủ, nhóm bàn hay đang tăng, Thảo đều mua một ít. "Nhiều mã là an toàn rồi!"',
     'Một mã Thảo chọn tăng 50%, nhưng vì chỉ có 4 triệu trong đó, khoản này thành 6 triệu, cả tài khoản chỉ tăng 2%. Còn việc theo dõi thì quá sức: 25 mã, mỗi mã 4 báo cáo quý, tức 100 báo cáo mỗi năm. Thảo không đọc nổi cái nào, nên có mã giảm 30% mà không biết vì sao.',
     'Đa dạng hóa không phải là sưu tầm mã. Mỗi mã nên trả lời được: vì sao mình mua, lý do đó còn đúng không, và khi nào mình sẽ bán. Muốn đa dạng rộng mà không theo dõi từng mã, có thể tìm hiểu quỹ chỉ số (ETF).'],
 lh='🗂️ Khi chia danh mục',L=['Mỗi mã cần một lý do mua viết ra','Chỉ giữ số mã mình theo dõi được','Mã quá nhỏ không tác động đến tài khoản','Muốn đa dạng rộng, tìm hiểu quỹ chỉ số'],
 share='người bạn có "bộ sưu tập" cổ phiếu',q='Bạn đang giữ bao nhiêu mã, và nhớ lý do mua được bao nhiêu mã?',tags=T.format('#dadanghoa #quanlydanhmuc'),
 alt=['Chuyện F0 tập 44: Tôi giữ 25 mã, không nhớ nổi vì sao mua','Danh mục của Thảo: 100 triệu chia vào 25 mã, mỗi mã khoảng 4 triệu','Một mã tăng 50%, 4 triệu thành 6 triệu, cả tài khoản chỉ tăng 2%','25 mã nhân 4 quý là 100 báo cáo mỗi năm, Thảo chưa đọc báo cáo nào','Ba câu hỏi cho từng mã: vì sao mua, còn đúng không, khi nào bán','Đủ mã để hiểu, không để sưu tầm']),
dict(tap=45,title='Chỉ báo thắng 9/10 lần, tôi thua khi dùng thật',
 ig=['Toàn thử 100 cách kết hợp chỉ báo trên dữ liệu 1 năm của 1 mã, rồi chọn cách đẹp nhất: 10 tín hiệu, thắng 9. "Tìm ra công thức thắng rồi!"',
     'Đem ra dùng thật cho 6 lệnh: thắng 2, thua 4. Con số 9/10 trên quá khứ không lặp lại.',
     'Thử nghĩ bằng đồng xu: một cách tung xu ngẫu nhiên thắng từ 9/10 lần trở lên có xác suất khoảng 1%. Nhưng thử 100 cách, khả năng có ít nhất một cách như vậy là khoảng 66%. Thử càng nhiều, càng dễ gặp một cách "đẹp" nhờ may.'],
 fb=['Toàn thử 100 cách kết hợp chỉ báo trên dữ liệu 1 năm của 1 mã, rồi chọn cách cho kết quả đẹp nhất: 10 tín hiệu, thắng 9. "Tìm ra công thức thắng rồi!" Toàn đem ra dùng thật cho 6 lệnh: thắng 2, thua 4.',
     'Vì sao vậy? Thử nghĩ bằng đồng xu: một "chỉ báo" chỉ là tung xu 10 lần thì xác suất thắng từ 9 lần trở lên khoảng 1%. Nhưng nếu thử 100 "chỉ báo" như thế, khả năng có ít nhất một cái thắng 9/10 lên tới khoảng 66%. Cách đẹp nhất được chọn sau khi đã biết kết quả, nên đẹp chưa chắc là đúng.',
     'Trước khi tin một công thức, hãy xem số tín hiệu có đủ nhiều không, thử trên giai đoạn và mã khác chưa dùng để chọn nó, xem nó có lý do hợp lý hay chỉ là trùng hợp, và nhớ tính cả phí, thuế.'],
 lh='📈 Trước khi dùng một chỉ báo "thần thánh"',L=['10 lần là quá ít để tin','Thử càng nhiều cách càng dễ gặp may','Kiểm tra trên dữ liệu chưa dùng','Tính cả phí và thuế khi đánh giá'],
 share='người bạn vừa tìm ra "công thức bất bại"',q='Bạn đã từng tin một chỉ báo vì nó "đúng" trên quá khứ chưa?',tags=T.format('#phantichkythuat #chibao'),
 alt=['Chuyện F0 tập 45: Chỉ báo thắng 9/10 lần, tôi thua khi dùng thật','Toàn thử 100 cách trên dữ liệu 1 mã 1 năm, cách đẹp nhất thắng 9/10','Dùng thật 6 lệnh: thắng 2, thua 4','Tung xu cho 100 cách, khoảng 66% khả năng có ít nhất 1 cách thắng 9/10','Câu hỏi trước khi tin một công thức: đủ tín hiệu chưa, thử trên dữ liệu khác chưa','Đẹp trên quá khứ chưa chắc đúng']),
dict(tap=46,title='Ngành tăng 80% năm ngoái, năm nay tôi dồn hết vào',
 ig=['Nhóm cổ phiếu ngành X tăng 80% năm ngoái, đứng đầu bảng. Đầu năm nay Yến dồn 100 triệu vào nhóm này. "Ngành này đang thời, dồn hết!"',
     'Yến không để ý: giá tăng 80% trong khi lợi nhuận ngành chỉ tăng 20%, nên P/E từ 10 lên 15 lần. Phần lớn tin tốt đã nằm trong giá.',
     'Năm nay nhóm X giảm 30%, Yến còn 70 triệu, cần tăng 43% mới về vốn. Cùng một ngành, người mua từ đầu năm ngoái vẫn lãi 26%.'],
 fb=['Nhóm cổ phiếu ngành X tăng 80% năm ngoái, đứng đầu bảng xếp hạng. "Ngành này đang thời, dồn hết!" Đầu năm nay Yến dồn 100 triệu vào nhóm này.',
     'Yến không để ý rằng giá tăng 80% trong khi lợi nhuận cả ngành chỉ tăng 20%. P/E trung bình vì thế từ 10 lần lên 15 lần (giá ×1,8 chia lãi ×1,2). Yến mua ở mức giá đắt hơn nhiều so với năm trước. Năm nay nhóm X giảm 30%, 100 triệu của Yến còn 70 triệu, cần tăng 43% mới về vốn. Trong khi đó, người mua từ đầu năm ngoái vẫn còn lãi 26%.',
     'Thành tích năm ngoái đã nằm trong giá, và không hứa hẹn gì cho năm sau. Trước khi mua một ngành đang "hot", hãy so tốc độ tăng giá với tăng lợi nhuận, xem định giá lúc mình mua, và đừng dồn hết vốn vào một ngành.'],
 lh='🔥 Khi muốn mua ngành đang "hot"',L=['Thành tích cũ không hứa năm sau','So tốc độ tăng giá với tăng lợi nhuận','Mua muộn thì gánh rủi ro lớn hơn','Không dồn hết vốn vào một ngành'],
 share='người bạn hay "đu" ngành hot',q='Bạn có từng mua một ngành chỉ vì nó tăng mạnh nhất năm trước không?',tags=T.format('#tamlydautu #dinhgia'),
 alt=['Chuyện F0 tập 46: Ngành tăng 80% năm ngoái, năm nay tôi dồn hết vào','Năm ngoái nhóm ngành X tăng 80%, lợi nhuận cả ngành tăng 20%','P/E từ 10 lần lên 15 lần lúc Yến mua','Năm nay nhóm X giảm 30%, 100 triệu còn 70 triệu, cần tăng 43% để về vốn','Câu hỏi trước khi mua ngành hot: giá tăng nhanh hơn lãi bao nhiêu','Năm ngoái tăng mạnh không hứa năm nay']),
dict(tap=47,title='Nhìn biểu đồ 5 ngày, tôi tưởng mã đang tăng mạnh',
 ig=['Huy mở biểu đồ 5 ngày của mã H: một đường dốc lên, từ 17.400đ lên 20.000đ (+15%). Huy mua 2.000 cổ phiếu, hết 40 triệu.',
     'Kéo khung thời gian ra: 3 tháng trước mã H ở 25.000đ (−20%), 1 năm trước ở 40.000đ (−50%). Nhịp tăng 5 ngày chỉ là một đoạn hồi trong xu hướng giảm.',
     'Hai tuần sau, nhịp hồi kết thúc, giá về 16.000đ. 40 triệu của Huy còn 32 triệu (−20%).'],
 fb=['Huy mở biểu đồ 5 ngày của mã H và thấy một đường dốc lên: từ 17.400đ lên 20.000đ, tăng 15%. "Đường đi lên dựng đứng!" Huy mua 2.000 cổ phiếu giá 20.000đ, hết 40 triệu.',
     'Nếu kéo khung thời gian ra, bức tranh khác hẳn: 3 tháng trước mã H ở 25.000đ, tức đang giảm 20%; 1 năm trước ở 40.000đ, tức đang giảm 50%. Nhịp tăng 5 ngày chỉ là một đoạn hồi trong xu hướng giảm. Hai tuần sau, nhịp hồi kết thúc, giá về 16.000đ, Huy mất 8 triệu.',
     'Biểu đồ khung ngắn, cộng với trục giá được phóng to, có thể làm một nhịp 15% trông như "dựng đứng". Hãy xem từ khung dài đến khung ngắn: khung năm cho biết xu hướng chính, khung ngày chỉ là nhịp.'],
 lh='📉 Khi nhìn biểu đồ giá',L=['Luôn xem nhiều khung thời gian','Khung dài cho biết xu hướng chính','Nhịp hồi ngắn hay xuất hiện khi giảm','Để ý trục giá trước khi kết luận'],
 share='người bạn chỉ xem biểu đồ 5 ngày',q='Bạn thường mở biểu đồ khung nào đầu tiên trước khi mua?',tags=T.format('#bieudo #phantichkythuat'),
 alt=['Chuyện F0 tập 47: Nhìn biểu đồ 5 ngày, tôi tưởng mã đang tăng mạnh','Biểu đồ 5 ngày: mã H từ 17.400 lên 20.000 đồng, tăng 15%','Khung 3 tháng giảm 20%, khung 1 năm giảm 50%','Hai tuần sau giá về 16.000 đồng, 40 triệu còn 32 triệu, giảm 20%','Trước khi đọc biểu đồ: xem khung bao lâu, xu hướng 1 năm, trục giá','Xem cả khung dài trước khi mua']),
]
if __name__=='__main__':
    p=os.path.join(HERE,'queue.json'); q=json.load(open(p,encoding='utf-8'))
    have={int(x['tap']) for x in q['queue']}; d0=datetime.date(2027,1,2)
    used={x['date'] for x in q['queue']}
    for k,e in enumerate(E):
        assert len(e['alt'])==6
        n16=len(ig(e).encode('utf-16-le'))//2; assert n16<=2100
        d=str(d0+datetime.timedelta(days=k)); assert d not in used
        if e['tap'] not in have: q['queue'].append({'tap':e['tap'],'date':d,'status':'pending','alt':e['alt'],'ig':ig(e),'fb':fb(e)})
        print(e['tap'],d,'IG',n16,'FB',len(fb(e)))
    json.dump(q,open(p,'w',encoding='utf-8'),ensure_ascii=False,indent=2); open(p,'a').write('\n')
