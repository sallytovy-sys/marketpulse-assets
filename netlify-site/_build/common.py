import html,os
REF='https://iboard.ssi.com.vn/open-account?mgm=8D0824'
FB='https://www.facebook.com/MarketPulse.Vn'; IG='https://www.instagram.com/marketpulse.vn'
E=html.escape
CSS='''
:root{--ink:#16112e;--mut:#5b6070;--bg:#fbfaf7;--card:#fff;--line:#e8e6df;--acc:#6b4ef5;--acc2:#7b5cff;--accbg:#efeaff;--ok:#0f9d6b;--warn:#fff4e5}
*{box-sizing:border-box}html{scroll-behavior:smooth}
body{margin:0;font-family:"Inter",system-ui,-apple-system,"Segoe UI",sans-serif;background:var(--bg);color:var(--ink);line-height:1.65;font-size:16px;-webkit-text-size-adjust:100%;font-optical-sizing:auto;-webkit-font-smoothing:antialiased;font-optical-sizing:auto;font-feature-settings:'cv03','cv04','cv09','cv11';letter-spacing:-.03em}
a{color:inherit}img,svg{max-width:100%}
.w{max-width:1140px;margin:0 auto;padding:0 22px}.n{max-width:780px}
header.top{position:sticky;top:0;z-index:50;background:rgba(251,250,247,.9);backdrop-filter:blur(10px);border-bottom:1px solid var(--line)}
.bar{display:flex;align-items:center;justify-content:space-between;height:70px;position:relative}
.brand{display:flex;align-items:center;gap:10px;font-weight:500;text-decoration:none;font-size:17px;letter-spacing:-.3px}
.logo{display:block;height:40px;width:auto}
.menu{display:flex;gap:6px;align-items:center}.menu a{padding:9px 14px;border-radius:999px;text-decoration:none;font-size:15px;color:var(--mut);font-weight:500}.menu a:hover{background:#efede6;color:var(--ink)}.menu a.on{color:var(--ink);background:#efede6}
.btn{display:inline-flex;align-items:center;gap:8px;padding:13px 24px;border-radius:999px;background:var(--ink);color:#fff!important;text-decoration:none;font-weight:500;font-size:15px;letter-spacing:-.02em;border:0;cursor:pointer;font-family:inherit;transition:transform .15s,box-shadow .15s}
.btn:hover{transform:translateY(-2px);box-shadow:0 8px 20px rgba(20,22,31,.18)}
.btn.p{background:var(--acc)}.btn.l{background:#fff;color:var(--ink)!important;border:1px solid var(--line)}.btn.sm{padding:10px 18px;font-size:14px}
.menu .btn{margin-left:8px;color:#fff!important}.menu .btn.l{color:var(--ink)!important;margin-left:10px}.menu .btn:hover{background:var(--ink)}.menu .btn.l:hover{background:#fff}
.burger{display:none;background:var(--ink);border:0;border-radius:12px;width:46px;height:46px;cursor:pointer;padding:0;flex-direction:column;align-items:center;justify-content:center;gap:5px}
.burger i{display:block;width:21px;height:2.5px;background:#fff;border-radius:2px;transition:.2s}
.burger.x i:nth-child(1){transform:translateY(7.5px) rotate(45deg)}.burger.x i:nth-child(2){opacity:0}.burger.x i:nth-child(3){transform:translateY(-7.5px) rotate(-45deg)}
.tag{display:inline-flex;align-items:center;gap:8px;padding:6px 14px;border-radius:999px;background:var(--accbg);color:var(--acc);font-size:13px;font-weight:500;letter-spacing:-.01em;margin-bottom:18px}
h1,h2,h3,h4{margin:0 0 18px;font-weight:400;letter-spacing:-.05em;line-height:1.06;font-feature-settings:'cv03','cv04','cv09','cv11'}
h1{font-size:clamp(44px,6.2vw,78px);letter-spacing:-.064em;line-height:.95}h2{font-size:clamp(36px,5vw,64px);letter-spacing:-.047em;line-height:1.06}h3{font-size:clamp(30px,3.6vw,48px);letter-spacing:-.052em;line-height:1.08}h4{font-size:20px;font-weight:500;letter-spacing:-.025em;line-height:1.25}
h1 i,h2 i,h3 i,.it{font-family:"Source Serif 4",Georgia,serif;font-style:italic;font-weight:400;letter-spacing:-.045em;font-feature-settings:normal}
.cta h3 i,.dark h3 i{color:#b9aef0}.hl{color:var(--acc)}
p{margin:0 0 16px;color:var(--mut);text-align:justify;text-wrap:pretty;font-size:17px;line-height:1.65;letter-spacing:-.02em}
.lead{font-size:18px;line-height:30px;max-width:640px;text-align:left}
section{padding:80px 0}.sm{padding:48px 0}
.hero{padding:76px 0 56px;background:radial-gradient(900px 400px at 85% -10%,#e4dcff 0,transparent 70%)}
.hero-g{display:grid;grid-template-columns:1.15fr .85fr;gap:40px;align-items:center}
.btns{display:flex;gap:12px;flex-wrap:wrap;margin-top:24px}
.note{font-size:13px;color:#8a8f9e;text-align:left}
.board{background:#0e0b1a;border-radius:26px;padding:24px;color:#fff;box-shadow:0 30px 60px -20px rgba(20,22,31,.45)}
.board .r{display:flex;justify-content:space-between;align-items:baseline;font-size:13px;color:#9aa0b4}.board b{font-size:34px;letter-spacing:-.04em;color:#fff;display:block;margin:4px 0 8px}
.board .up{color:#37d6a0;font-size:14px;font-weight:600}.board .dn{color:#ff7a8a;font-weight:600}
.tick{display:flex;justify-content:space-between;padding:10px 0;border-top:1px solid #272b3a;font-size:14px}.tick span:first-child{color:#cfd3e2}
.phone{display:flex;justify-content:center}.phone img{width:min(100%,380px);height:auto;filter:drop-shadow(0 30px 40px rgba(20,22,31,.25))}
.facts{display:grid;grid-template-columns:repeat(3,1fr);gap:16px}.facts div{border-left:3px solid var(--acc);padding-left:16px}.facts b{display:block;font-weight:400;font-size:30px;letter-spacing:-.05em}.facts span{font-size:14px;color:var(--mut)}
.shot{margin:18px 0;border:1px solid var(--line);border-radius:20px;overflow:hidden;background:#fff}.shot img{display:block;width:100%;height:auto}.shot figcaption{padding:10px 16px;font-size:13px;color:var(--mut);border-top:1px solid var(--line)}figure{margin:0}
.stats{display:grid;grid-template-columns:repeat(3,1fr);gap:16px}
.stat{background:var(--card);border:1px solid var(--line);border-radius:22px;padding:26px}
.stat b{display:block;font-weight:400;font-size:56px;letter-spacing:-.06em;line-height:1;color:var(--acc);margin-bottom:8px}.stat span{color:var(--mut);font-size:15px}
.grid{display:grid;gap:18px;grid-template-columns:repeat(auto-fit,minmax(250px,1fr))}
.card{background:var(--card);border:1px solid var(--line);border-radius:22px;padding:26px}
.card h4{margin-bottom:8px}.card p{font-size:15px;margin:0;text-align:left}
.step-n{width:38px;height:38px;border-radius:12px;background:var(--accbg);color:var(--acc);display:grid;place-items:center;font-weight:700;margin-bottom:14px}
.price{display:grid;grid-template-columns:1fr 1fr;gap:20px}
.pc{border-radius:28px;padding:34px;background:#fff;border:1px solid var(--line)}.pc.d{background:var(--ink);color:#fff;border-color:var(--ink)}.pc.d p{color:#b8bdd0}.pc.d .big small{color:#9aa0b4}
.big{font-size:54px;font-weight:400;letter-spacing:-.06em;line-height:1;margin:8px 0 6px}.big small{font-size:16px;font-weight:500;color:var(--mut);letter-spacing:0}
ul.ck{list-style:none;padding:0;margin:18px 0 24px}ul.ck li{position:relative;padding:7px 0 7px 32px;color:inherit;font-size:15px;line-height:1.5;text-align:left}
ul.ck li:before{content:"✓";position:absolute;left:0;top:8px;width:21px;height:21px;border-radius:50%;background:var(--accbg);color:var(--acc);font-size:12px;font-weight:700;display:grid;place-items:center}
.pc.d ul.ck li:before{background:rgba(255,255,255,.14);color:#fff}
.dark{background:var(--ink);color:#fff}.dark p{color:#b8bdd0}.dark .tag{background:rgba(255,255,255,.1);color:#d7c9ff}
.cta{background:var(--ink);color:#fff;border-radius:32px;padding:56px 32px;text-align:center}.cta p{color:#b8bdd0;text-align:center;max-width:620px;margin:0 auto 14px}.cta .btns{justify-content:center}
details{background:#fff;border:1px solid var(--line);border-radius:18px;margin-bottom:10px;overflow:hidden}
summary{cursor:pointer;font-weight:500;font-size:17px;letter-spacing:-.02em;padding:18px 54px 18px 22px;list-style:none;position:relative;line-height:1.4}summary::-webkit-details-marker{display:none}
summary:after{content:"+";position:absolute;right:20px;top:50%;transform:translateY(-50%);font-size:24px;color:var(--acc);font-weight:400}details[open] summary:after{content:"–"}
details p{padding:0 22px 20px;margin:0}details[open]{border-color:#cdbdfc}
.badge{display:inline-block;background:var(--accbg);color:var(--acc);padding:3px 10px;border-radius:999px;font-size:12px;font-weight:600}
.ac{font-size:clamp(52px,9vw,88px);font-weight:400;letter-spacing:-.04em;color:var(--acc);line-height:1}
.alert{background:var(--warn);border:1px solid #f6d9a8;border-radius:18px;padding:22px 24px;margin:20px 0}.alert h4{color:#8a5200}.alert ul.ck li:before{background:#ffe2b0;color:#8a5200}
.steps{counter-reset:s}.stp{display:grid;grid-template-columns:54px 1fr;gap:18px;padding:28px 0;border-top:1px solid var(--line)}
.stp .no{width:46px;height:46px;border-radius:14px;background:var(--ink);color:#fff;display:grid;place-items:center;font-weight:700}
.stp ol{padding-left:20px;margin:10px 0}.stp li{color:var(--mut);margin-bottom:6px;text-align:left}
.pil{display:grid;grid-template-columns:300px 1fr;gap:30px;padding:36px 0;border-top:1px solid var(--line)}.pimg img{width:100%;height:auto;border-radius:20px;display:block}.pimg small{display:block;color:var(--mut);font-size:13px}
.pil .pc2{font-size:60px;font-weight:400;letter-spacing:-.06em;color:var(--acc);line-height:1}.pil small{display:block;color:var(--mut);font-size:13px;margin-top:4px}
.chips{display:flex;flex-wrap:wrap;gap:8px;margin:12px 0 18px}.chips span{background:#fff;border:1px solid var(--line);border-radius:999px;padding:6px 14px;font-size:14px}
form{display:grid;gap:14px}label{font-size:14px;font-weight:600;display:grid;gap:6px}
input,textarea{font:inherit;padding:14px 16px;border:1px solid var(--line);border-radius:14px;background:#fff;width:100%}input:focus,textarea:focus{outline:2px solid var(--acc2);border-color:transparent}
.fbox{background:#fff;border:1px solid var(--line);border-radius:26px;padding:32px}
.prose h2{font-size:26px;font-weight:500;letter-spacing:-.035em;margin:38px 0 10px}.prose p{font-size:16.5px;line-height:1.8}
.art{padding:46px 0 10px}.art h1{font-size:clamp(32px,5vw,50px);letter-spacing:-.055em;line-height:1.05}
.meta{display:flex;gap:8px;flex-wrap:wrap;margin:6px 0 28px}.meta span{font-size:13px;background:#fff;border:1px solid var(--line);border-radius:999px;padding:5px 13px;color:var(--mut)}
.thumb{display:block;width:100%;height:auto;aspect-ratio:1200/630;object-fit:cover}.cover{width:100%;height:auto;border-radius:22px;margin:0 0 26px;display:block}
.art h2{font-size:27px;font-weight:500;letter-spacing:-.035em;margin:38px 0 10px}.art h3{font-size:21px;font-weight:500;letter-spacing:-.03em;margin:26px 0 8px}
.art p,.art li{font-size:17px;line-height:1.8;letter-spacing:-.015em;color:#3b3f4d;text-align:justify}.art li{margin-bottom:6px}
.tw{overflow-x:auto;margin:20px 0;border-radius:14px;border:1px solid #cfccc2;-webkit-overflow-scrolling:touch}
.art table{border-collapse:collapse;width:100%;min-width:520px;background:#fff}
.art th,.art td{border:1px solid #cfccc2;padding:11px 13px;font-size:15px;line-height:1.5;text-align:left;vertical-align:top;color:#2b2e3a}.art th{background:#f1eefc}
.pbar{position:fixed;top:0;left:0;height:3px;background:var(--acc);width:0;z-index:99}
.follow{text-align:center;background:linear-gradient(180deg,transparent,#efe9ff)}.follow p{text-align:center;max-width:620px;margin:0 auto 14px}.follow .btns{justify-content:center;align-items:center}
.soc{width:48px;height:48px;border-radius:50%;background:#fff;border:1px solid var(--line);display:grid;place-items:center}
footer{background:#0e0b1a;color:#c8ccdb;padding:54px 0 30px}footer a{text-decoration:none}footer p{color:#9aa0b4;text-align:left;font-size:14px}
.fg{display:grid;grid-template-columns:1.4fr 1fr 1fr;gap:30px}.fg h5{color:#fff;margin:0 0 12px;font-size:14px}.fg a{display:block;padding:4px 0;font-size:14px;color:#c8ccdb}.fg a:hover{color:#fff}
.legal{border-top:1px solid #272b3a;margin-top:30px;padding-top:20px;font-size:13px;color:#8a8fa3}
@media(max-width:860px){.hero-g,.price,.fg{grid-template-columns:1fr}.facts{grid-template-columns:1fr}.phone img{width:min(78%,320px)}.stats{grid-template-columns:1fr}.pil{grid-template-columns:1fr;gap:14px}
.burger{display:flex}.menu{display:none;position:absolute;top:70px;left:-22px;right:-22px;background:#fff;flex-direction:column;align-items:stretch;gap:0;padding:8px 22px 18px;border-bottom:1px solid var(--line);box-shadow:0 20px 30px rgba(0,0,0,.08)}.menu.open{display:flex}
.menu a{padding:15px 4px;border-radius:0;border-bottom:1px solid var(--line);font-size:17px;color:var(--ink)}.menu .btn{margin:14px 0 0;justify-content:center;border-bottom:0;font-size:16px}.menu .btn.l{margin-left:0;margin-top:10px}
section{padding:54px 0}.hero{padding:44px 0 30px}.stp{grid-template-columns:1fr}.cta{padding:42px 20px;border-radius:26px}.pc{padding:26px}.big{font-size:44px}}
'''
JS='''var b=document.querySelector('.burger'),m=document.querySelector('.menu');b.onclick=function(){m.classList.toggle('open');b.classList.toggle('x')};
var pb=document.querySelector('.pbar');if(pb)addEventListener('scroll',function(){var h=document.documentElement;pb.style.width=(h.scrollTop/(h.scrollHeight-h.clientHeight)*100)+'%'});'''
FBI='<svg width="24" height="24" viewBox="0 0 24 24" fill="#1877F2"><path d="M24 12a12 12 0 1 0-13.9 11.9v-8.4H7.1V12h3V9.4c0-3 1.8-4.7 4.5-4.7 1.3 0 2.7.2 2.7.2v3h-1.5c-1.5 0-2 .9-2 1.9V12h3.4l-.5 3.5h-2.9v8.4A12 12 0 0 0 24 12z"/></svg>'
IGI='<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="#E1306C" stroke-width="2"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r="1" fill="#E1306C"/></svg>'
NAV=[('/','Trang chủ'),('/lo-trinh','Lộ trình'),('/mo-tai-khoan','Mở tài khoản'),('/kho-kien-thuc/','Kho kiến thức'),('/ve-chung-toi','Về chúng tôi')]
def layout(title,desc,body,on='',extra=''):
    m=''.join(f'<a href="{h}"{" class=on" if h==on else ""}>{t}</a>' for h,t in NAV)
    return f'''<!doctype html><html lang="vi"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{E(title)}</title><meta name="description" content="{E(desc)}"><meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}"><meta name="theme-color" content="#16112e"><link rel="icon" type="image/svg+xml" href="/img/icon.svg"><link rel="apple-touch-icon" href="/img/og.jpg"><meta property="og:image" content="/img/og.jpg"><meta property="og:type" content="website"><link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Inter:opsz,wght@14..32,400..700&family=Source+Serif+4:ital,opsz,wght@1,8..60,400&subset=vietnamese&display=swap&display=swap" rel="stylesheet"><style>{CSS}</style></head><body>{extra}
<header class="top"><div class="w bar"><a class="brand" href="/" aria-label="MarketPulse.vn – Chứng Khoán Từ Số 0"><img class="logo" src="/img/logo-light.svg" width="156" height="40" alt="MarketPulse.vn"></a><nav class="menu" id="menu">{m}<a class="btn l sm" href="/lo-trinh">Xem lộ trình</a><a class="btn sm" href="/mo-tai-khoan">Mở tài khoản</a></nav><button class="burger" aria-label="Mở menu"><i></i><i></i><i></i></button></div></header>
<main>{body}
<section class="follow"><div class="w"><h3>Theo dõi mỗi ngày để <i>tự học!</i></h3><p>Kiến thức nằm trên website. Hằng ngày, hãy theo dõi Facebook và Instagram MarketPulse.Vn để tự học đều đặn và không bỏ lỡ nội dung mới.</p><div class="btns"><a class="btn" href="{FB}" target="_blank" rel="noopener">Theo dõi Facebook</a><a class="btn p" href="{IG}" target="_blank" rel="noopener">Theo dõi Instagram</a><a class="soc" href="{FB}" target="_blank" rel="noopener" aria-label="Facebook">{FBI}</a><a class="soc" href="{IG}" target="_blank" rel="noopener" aria-label="Instagram">{IGI}</a></div></div></section></main>
<footer><div class="w"><div class="fg"><div><a class="brand" href="/" aria-label="MarketPulse.vn"><img class="logo" src="/img/logo-dark.svg" width="156" height="40" alt="MarketPulse.vn" style="height:44px"></a><strong style="display:block;color:#fff;margin-top:10px;font-weight:600">Chứng Khoán Từ Số 0</strong><p style="margin-top:14px">Học chứng khoán từ con số 0, dễ hiểu như bạn bè. Nội dung giáo dục, không phải lời khuyên đầu tư.</p></div><div><h5>Khám phá</h5><a href="/lo-trinh">Lộ trình</a><a href="/kho-kien-thuc/">Kho kiến thức</a><a href="/mo-tai-khoan">Mở tài khoản</a><a href="/ho-tro-mo-tai-khoan">Hỗ trợ 1-1</a><a href="/ve-chung-toi">Về chúng tôi</a></div><div><h5>Thông tin</h5><a href="/cau-hoi-thuong-gap">Câu hỏi thường gặp</a><a href="/privacy-policy">Chính sách bảo mật</a><a href="/terms-conditions">Điều khoản</a><a href="/contact">Liên hệ</a><a href="{FB}" target="_blank" rel="noopener">Facebook</a><a href="{IG}" target="_blank" rel="noopener">Instagram</a></div></div><div class="legal">© 2026 MarketPulse.vn · Chứng Khoán Từ Số 0. Nội dung mang tính giáo dục, không phải lời khuyên đầu tư hay cam kết lợi nhuận.</div></div></footer><script>{JS}</script></body></html>'''
def write(out,path,s):
    fp=os.path.join(out,path.strip('/'),'index.html') if not path.endswith('.html') else os.path.join(out,path.strip('/'))
    os.makedirs(os.path.dirname(fp),exist_ok=True); open(fp,'w',encoding='utf-8').write(s)
def head(tag,h,lead=''):
    return f'<section class="hero"><div class="w"><span class="tag">{tag}</span><h1 style="font-size:clamp(40px,5.4vw,68px)">{h}</h1>{f"<p class=lead>{lead}</p>" if lead else ""}</div></section>'
def cta(h='Sẵn sàng bắt đầu <i>hành trình?</i>',p='Học từng bước, rồi mở tài khoản SSI trong khoảng 5 phút.',b=None):
    b=b or f'<a class="btn p" href="/mo-tai-khoan">Xem hướng dẫn mở tài khoản</a>'
    return f'<section class="sm"><div class="w"><div class="cta"><h3>{h}</h3><p>{p}</p><div class="btns">{b}</div></div></div></section>'
