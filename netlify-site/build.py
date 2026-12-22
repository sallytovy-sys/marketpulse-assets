import os,re,glob,shutil,markdown,html
SRC='/home/claude/marketpulse-assets/framer-backup/kho-kien-thuc'
OUT='/home/claude/site-out'
REF='https://iboard.ssi.com.vn/open-account?mgm=8D0824'
FB='https://www.facebook.com/MarketPulse.Vn'; IG='https://www.instagram.com/marketpulse.vn'
shutil.rmtree(OUT,ignore_errors=True); os.makedirs(OUT+'/kho-kien-thuc')
CSS='''
:root{--black:#1a1a1a;--grey:#6d6d6d;--smoke:#f7f7f7;--purple:#8554ff;--line:rgba(26,26,26,.1)}
*{box-sizing:border-box}html{scroll-behavior:smooth}
body{margin:0;font-family:"Inter",system-ui,-apple-system,"Segoe UI",sans-serif;background:var(--smoke);color:var(--black);line-height:1.6;letter-spacing:-.2px}
a{color:inherit}img{max-width:100%}
.wrap{max-width:1120px;margin:0 auto;padding:0 20px}
header.nav{position:sticky;top:0;z-index:20;background:rgba(247,247,247,.92);backdrop-filter:blur(8px);border-bottom:1px solid var(--line)}
.nav .wrap{display:flex;align-items:center;justify-content:space-between;height:68px}
.logo{font-weight:600;font-size:18px;text-decoration:none;letter-spacing:-.5px}
.menu{display:flex;gap:26px;align-items:center}.menu a{text-decoration:none;font-size:15px;color:var(--grey)}.menu a:hover,.menu a.on{color:var(--black)}
.btn{display:inline-block;padding:12px 22px;border-radius:999px;background:var(--black);color:#fff!important;text-decoration:none;font-weight:500;font-size:15px;border:0;cursor:pointer}
.btn.purple{background:var(--purple)}.btn.light{background:#fff;color:var(--black)!important;border:1px solid var(--line)}
.burger{display:none;background:var(--black);border:0;border-radius:10px;width:44px;height:44px;cursor:pointer;padding:0}
.burger span{display:block;width:20px;height:2.5px;background:#fff;margin:4px auto;border-radius:2px}
.chip{display:inline-block;padding:6px 14px;border-radius:999px;background:#fff;border:1px solid var(--line);font-size:13px;color:var(--grey);margin-bottom:18px}
h1,h2,h3{font-weight:400;letter-spacing:-2px;line-height:1.08;margin:0 0 18px}
h1{font-size:clamp(40px,7vw,78px);letter-spacing:-4px}h2{font-size:clamp(32px,5vw,56px)}h3{font-size:clamp(28px,4vw,44px)}
p{color:var(--grey);font-size:17px;margin:0 0 16px;text-align:justify}
section{padding:72px 0}.hero{padding:90px 0 60px}.hero p{max-width:640px;font-size:19px}
.btns{display:flex;gap:12px;flex-wrap:wrap;margin-top:22px}
.grid{display:grid;gap:18px;grid-template-columns:repeat(auto-fit,minmax(240px,1fr))}
.card{background:#fff;border:1px solid var(--line);border-radius:20px;padding:26px}
.card h4{margin:0 0 8px;font-size:20px;font-weight:500;letter-spacing:-.5px}.card p{font-size:15px;margin:0}
.num{font-size:14px;color:var(--purple);font-weight:600;margin-bottom:8px}
.dark{background:var(--black);color:#fff}.dark p{color:rgba(255,255,255,.8)}.dark .chip{background:rgba(255,255,255,.1);color:#fff;border-color:rgba(255,255,255,.2)}
.follow{text-align:center}.follow p{text-align:center;max-width:620px;margin:0 auto 18px}.follow .btns{justify-content:center}
.soc{display:inline-flex;width:46px;height:46px;border-radius:50%;background:#fff;align-items:center;justify-content:center}
.card a.more{display:inline-block;margin-top:14px;font-size:14px;font-weight:500}
details{background:#fff;border:1px solid var(--line);border-radius:16px;padding:18px 22px;margin-bottom:10px}summary{cursor:pointer;font-weight:500;font-size:17px}
details p{margin:12px 0 0}
footer{background:#fff;border-top:1px solid var(--line);padding:40px 0;margin-top:40px}
footer .wrap{display:flex;gap:24px;justify-content:space-between;flex-wrap:wrap;align-items:flex-start}
footer p{font-size:13px;text-align:left;max-width:520px}footer nav{display:flex;gap:18px;flex-wrap:wrap;font-size:13px}footer nav a{text-decoration:none;color:var(--grey);text-transform:uppercase}
.article{max-width:760px;margin:0 auto;padding:50px 20px 20px}
.article h1{font-size:clamp(30px,5vw,46px);letter-spacing:-2px}
.meta{display:flex;gap:10px;flex-wrap:wrap;margin-bottom:26px}
.article h2{font-size:26px;letter-spacing:-.6px;line-height:1.3;margin:34px 0 10px}.article h3{font-size:21px;letter-spacing:-.4px;margin:26px 0 8px}
.article p,.article li{font-size:17px;line-height:1.75;color:#4a4a4a;text-align:justify}
.article .tw{overflow-x:auto;margin:18px 0}
.article table{border-collapse:collapse;width:100%;min-width:480px;background:#fff}
.article th,.article td{border:1px solid #bdbdbd;padding:10px 12px;font-size:15px;line-height:1.45;text-align:left;vertical-align:top;color:#333}
.article th{background:#f0f0f0}
.warn{font-size:13px;color:var(--grey)}
@media(max-width:810px){.menu{display:none;position:absolute;top:68px;left:0;right:0;background:#fff;flex-direction:column;align-items:stretch;gap:0;padding:8px 20px 16px;border-bottom:1px solid var(--line);box-shadow:0 12px 24px rgba(0,0,0,.08)}
.menu.open{display:flex}.menu a{padding:14px 0;font-size:17px;color:var(--black);border-bottom:1px solid var(--line)}.menu .btn{display:none}.burger{display:block}
.nav .wrap{position:relative}section{padding:48px 0}.hero{padding:50px 0 30px}}
'''
JS='''document.querySelector('.burger').onclick=function(){var m=document.querySelector('.menu');m.classList.toggle('open');this.setAttribute('aria-expanded',m.classList.contains('open'))};'''
FBI='<svg width="22" height="22" viewBox="0 0 24 24" fill="#1877F2"><path d="M24 12a12 12 0 1 0-13.9 11.9v-8.4H7.1V12h3V9.4c0-3 1.8-4.7 4.5-4.7 1.3 0 2.7.2 2.7.2v3h-1.5c-1.5 0-2 .9-2 1.9V12h3.4l-.5 3.5h-2.9v8.4A12 12 0 0 0 24 12z"/></svg>'
IGI='<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="#E1306C" stroke-width="2"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r="1" fill="#E1306C"/></svg>'
NAV=[('/','Trang chủ'),('/lo-trinh','Lộ trình'),('/mo-tai-khoan','Mở tài khoản'),('/kho-kien-thuc/','Kho kiến thức'),('/ve-chung-toi','Về chúng tôi')]
def page(path,title,desc,body,on=''):
    m=''.join(f'<a href="{h}"{" class=on" if h==on else ""}>{t}</a>' for h,t in NAV)
    return f'''<!doctype html><html lang="vi"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{html.escape(title)}</title><meta name="description" content="{html.escape(desc)}"><link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&display=swap" rel="stylesheet"><style>{CSS}</style></head><body>
<header class="nav"><div class="wrap"><a class="logo" href="/">Chứng Khoán Từ Số 0</a><nav class="menu">{m}<a class="btn" href="/mo-tai-khoan">Mở tài khoản</a></nav><button class="burger" aria-label="Menu"><span></span><span></span><span></span></button></div></header>
<main>{body}
<section class="follow"><div class="wrap"><h3>Theo dõi mỗi ngày để tự học!</h3><p>Kiến thức nằm trên website. Hằng ngày, hãy theo dõi Facebook và Instagram MarketPulse.Vn để tự học đều đặn và không bỏ lỡ nội dung mới.</p><div class="btns"><a class="btn" href="{FB}" target="_blank" rel="noopener">Theo dõi Facebook</a><a class="btn purple" href="{IG}" target="_blank" rel="noopener">Theo dõi Instagram</a><a class="soc" href="{FB}" target="_blank" rel="noopener" aria-label="Facebook">{FBI}</a><a class="soc" href="{IG}" target="_blank" rel="noopener" aria-label="Instagram">{IGI}</a></div></div></section></main>
<footer><div class="wrap"><div><strong>Chứng Khoán Từ Số 0</strong><p>© 2026 MarketPulse.vn. Nội dung mang tính giáo dục, không phải lời khuyên đầu tư.</p></div><nav><a href="/privacy-policy">Chính sách bảo mật</a><a href="/cau-hoi-thuong-gap">Câu hỏi thường gặp</a><a href="/terms-conditions">Điều khoản</a></nav></div></footer><script>{JS}</script></body></html>'''
def write(p,s):
    fp=OUT+p; os.makedirs(os.path.dirname(fp),exist_ok=True); open(fp,'w',encoding='utf-8').write(s)
# articles
arts=[]
for f in sorted(glob.glob(SRC+'/*.md')):
    t=open(f,encoding='utf-8').read(); _,fm,body=t.split('---\n',2)
    d=dict(l.split(': ',1) for l in fm.strip().split('\n') if ': ' in l)
    h=markdown.markdown(body,extensions=['tables'])
    h=re.sub(r'(<table>.*?</table>)',r'<div class="tw">\1</div>',h,flags=re.S)
    d['html']=h; arts.append(d)
arts.sort(key=lambda a:a['date'],reverse=True)
def card(a): return f'<div class="card"><div class="num">{a["pillar"]}</div><h4>{html.escape(a["title"])}</h4><p>{html.escape(a["description"])}</p><a class="more" href="/kho-kien-thuc/{a["slug"]}">Đọc bài →</a></div>'
for a in arts:
    btn=f'<div class="btns"><a class="btn" href="/mo-tai-khoan">Xem hướng dẫn chi tiết mở tài khoản</a></div>' if a['show_account_button']=='true' else ''
    others=''.join(card(b) for b in arts if b['slug']!=a['slug'])[:0]
    body=f'<article class="article"><a href="/kho-kien-thuc/" class="warn">← Về kho kiến thức</a><div style="height:14px"></div><h1>{html.escape(a["title"])}</h1><div class="meta"><span class="chip">{a["date"]}</span><span class="chip">{a["pillar"]}</span><span class="chip">{a["duration"]}</span></div>{a["html"]}{btn}<p class="warn">Nội dung mang tính giáo dục, không phải lời khuyên đầu tư.</p></article>'
    write(f'/kho-kien-thuc/{a["slug"]}.html',page('',a['title']+' | Market Pulse VN',a['description'],body,'/kho-kien-thuc/'))
lst=f'<section class="hero"><div class="wrap"><span class="chip">Kho kiến thức</span><h1>Kho kiến thức<br>cho người mới</h1><p>Học chứng khoán từng bước, mỗi bài có ví dụ bằng số tiền thật. Mỗi bài thuộc một trụ cột trong lộ trình học, bạn có thể quay lại tra cứu bất cứ lúc nào.</p></div></section><section style="padding-top:0"><div class="wrap"><div class="grid">{"".join(card(a) for a in arts)}</div></div></section>'
write('/kho-kien-thuc/index.html',page('','Kho kiến thức chứng khoán | Market Pulse VN','Thư viện bài học chứng khoán cho người mới, dễ hiểu và có hướng dẫn từng bước.',lst,'/kho-kien-thuc/'))
# home
feat=[a for a in arts if a['featured']=='true'][:2] or arts[:2]
home=f'''<section class="hero"><div class="wrap"><span class="chip">Dành cho người mới bắt đầu</span><h1>Chứng khoán từ con số 0,<br>dễ hiểu như bạn bè</h1><p>Học từng bước, hiểu rủi ro, rồi mới quyết định mở tài khoản và bỏ tiền vào thị trường.</p><div class="btns"><a class="btn" href="/lo-trinh">Xem lộ trình học</a><a class="btn light" href="/ho-tro-mo-tai-khoan">Hỗ trợ mở tài khoản 1-1</a><a class="btn purple" href="/mo-tai-khoan">Hướng dẫn mở tài khoản SSI</a></div><p class="warn" style="margin-top:20px">Nội dung giáo dục, không phải lời khuyên đầu tư hay cam kết lợi nhuận.</p></div></section>
<section><div class="wrap"><span class="chip">Lộ trình</span><h2>Bắt đầu theo<br>đúng thứ tự</h2><p style="max-width:640px">Đi từ hiểu chứng khoán, biết rủi ro, đến mở tài khoản và đặt lệnh đầu tiên. Sau đó là quản lý danh mục và học dài hạn.</p><div class="grid" style="margin-top:28px"><div class="card"><div class="num">1</div><h4>Hiểu chứng khoán</h4><p>Cổ phiếu, VN-Index và ai mua bán với ai.</p></div><div class="card"><div class="num">2</div><h4>Biết rủi ro</h4><p>Khi nào có thể lỗ và số tiền nào không nên đưa vào.</p></div><div class="card"><div class="num">3</div><h4>Mở tài khoản</h4><p>Đăng ký trên website SSI rồi xác thực bằng VNeID trong khoảng 5 phút.</p></div><div class="card"><div class="num">4</div><h4>Đặt lệnh đầu tiên</h4><p>Làm quen bảng giá và mua thử với số tiền nhỏ.</p></div></div></div></section>
<section class="dark"><div class="wrap"><span class="chip">Mở tài khoản</span><h2>Mở tài khoản SSI<br>trong 5 phút</h2><p style="max-width:640px">Chuẩn bị 30 giây, rồi làm theo 3 bước. Mở tài khoản chưa phải là đầu tư, bạn chưa cần nạp tiền ngay. Mã giới thiệu: <strong>8D0824</strong>.</p><div class="btns"><a class="btn light" href="/mo-tai-khoan">Xem hướng dẫn</a><a class="btn purple" href="{REF}">Mở tài khoản SSI</a></div></div></section>
<section><div class="wrap"><span class="chip">Vì sao chọn kênh này</span><h2>Dễ hiểu, trung thực,<br>đồng hành</h2><div class="grid" style="margin-top:28px"><div class="card"><h4>Ví dụ số thật</h4><p>Giải thích bằng ví dụ số tiền thật, không dùng thuật ngữ mà không giải nghĩa.</p></div><div class="card"><h4>Nói rõ rủi ro</h4><p>Không phím hàng, không hô hào làm giàu nhanh, không cam kết lợi nhuận.</p></div><div class="card"><h4>Đồng hành</h4><p>Mở tài khoản xong, bạn nhận lộ trình tự học qua email và tự học mỗi ngày cùng Facebook, Instagram MarketPulse.Vn.</p></div></div></div></section>
<section style="padding-top:0"><div class="wrap"><span class="chip">Kho kiến thức</span><h2>Kho kiến thức cho người mới</h2><p>Mỗi bài thuộc một trụ cột trong lộ trình học. Đọc theo thứ tự hoặc quay lại tra cứu khi cần.</p><div class="grid" style="margin-top:24px">{"".join(card(a) for a in feat)}</div><div class="btns"><a class="btn light" href="/kho-kien-thuc/">Xem tất cả bài</a></div></div></section>
<section style="padding-top:0"><div class="wrap"><span class="chip">Nỗi lo thường gặp</span><h2>Đừng để nỗi lo<br>cản bước bạn.</h2><div class="grid" style="margin-top:24px"><div class="card"><h4>Sợ mất tiền</h4><p>Hiểu rủi ro trước, bắt đầu bằng số tiền nhỏ bạn chấp nhận được.</p></div><div class="card"><h4>Không biết bắt đầu từ đâu</h4><p>Lộ trình 5 trụ cột đi từ con số 0, từng bước một.</p></div><div class="card"><h4>Ngại bị dắt mũi</h4><p>Kênh nói rõ rủi ro, không phím hàng, không hứa hẹn lợi nhuận.</p></div></div></div></section>
<section class="dark"><div class="wrap"><h3>Cần người hướng dẫn trực tiếp?</h3><p style="max-width:640px">Để lại họ tên theo CCCD, số điện thoại Zalo và email. Mình sẽ liên hệ và hướng dẫn bạn mở tài khoản từng bước, 1-1.</p><div class="btns"><a class="btn light" href="/ho-tro-mo-tai-khoan">Đăng ký hỗ trợ 1-1</a></div></div></section>'''
write('/index.html',page('','Chứng Khoán Từ Số 0 | Học chứng khoán cho người mới','Học chứng khoán từ con số 0: lộ trình dễ hiểu, hướng dẫn mở tài khoản SSI trong 5 phút và cách đầu tư có trách nhiệm.',home,'/'))
write('/404.html',page('','404 | Market Pulse VN','Không tìm thấy trang','<section class="hero"><div class="wrap"><h1>404</h1><h2>Ôi! Không tìm thấy trang</h2><p>Trang này không tồn tại hoặc đã được chuyển đi.</p><a class="btn" href="/">Về trang chủ</a></div></section>'))
open(OUT+'/netlify.toml','w').write('[build]\n  publish = "."\n[[redirects]]\n  from = "/kho-kien-thuc/:slug"\n  to = "/kho-kien-thuc/:slug.html"\n  status = 200\n')
print(len(arts),'bài')
