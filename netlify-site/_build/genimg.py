import os
OUT='/home/claude/site-src/img'
W,H=1200,630
GR={1:('#4F2FE8','#9C82FF'),2:('#2B1E8A','#6B4EF5'),3:('#6B4EF5','#CDBFFF'),4:('#16112E','#5A3BEF'),5:('#0E0B1A','#7B5CFF')}
G='#37D6A0';R='#FF6B81';Y='#FFC857';WH='#FFFFFF'
def card(x,y,w,h,r=24,fill='#fff',op=1,extra=''): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" fill-opacity="{op}" {extra}/>'
def txt(x,y,s,size=28,fill='#16112E',w=700,anchor='middle',op=1): return f'<text x="{x}" y="{y}" font-family="Inter,Arial,sans-serif" font-size="{size}" font-weight="{w}" fill="{fill}" fill-opacity="{op}" text-anchor="{anchor}">{s}</text>'
def coin(x,y,r=46,s='₫'): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{Y}"/><circle cx="{x}" cy="{y}" r="{r-9}" fill="none" stroke="#E5A82E" stroke-width="4"/>'+txt(x,y+r*0.3,s,r*0.85,'#B7791F',800)
def stack(x,y,n,w=130):
    o=''
    for i in range(n):
        yy=y-i*26
        o+=f'<ellipse cx="{x}" cy="{yy+16}" rx="{w/2}" ry="22" fill="#E5A82E"/><rect x="{x-w/2}" y="{yy-10}" width="{w}" height="26" fill="#F5B93C"/><ellipse cx="{x}" cy="{yy-10}" rx="{w/2}" ry="22" fill="{Y}"/><ellipse cx="{x}" cy="{yy-10}" rx="{w/2-14}" ry="14" fill="none" stroke="#E5A82E" stroke-width="3"/>'
    return o
def candles(x0,y0,vals,gap=52):
    o=''
    for i,(a,b,hi,lo) in enumerate(vals):
        x=x0+i*gap; up=b<a; c=G if up else R
        o+=f'<line x1="{x}" y1="{hi}" x2="{x}" y2="{lo}" stroke="{c}" stroke-width="5" stroke-linecap="round"/><rect x="{x-14}" y="{min(a,b)}" width="28" height="{abs(a-b)}" rx="6" fill="{c}"/>'
    return o
def motif(k):
    if k=='coins': return stack(470,470,4)+stack(640,490,6)+stack(790,470,3)+coin(560,250,52)+coin(730,200,40)
    if k=='dice': return card(380,230,190,190,34,WH)+''.join(f'<circle cx="{x}" cy="{y}" r="15" fill="#16112E"/>' for x,y in [(425,275),(525,275),(475,325),(425,375),(525,375)])+card(640,200,280,230,28,WH,.96)+f'<polyline points="665,390 730,340 780,365 850,285 895,235" fill="none" stroke="{G}" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/>'+txt(780,470,'hiểu rõ, không đoán mò',24,WH,600)
    if k=='warn': return f'<path d="M600 170 L800 500 H400 Z" fill="{Y}" stroke="{Y}" stroke-width="30" stroke-linejoin="round"/><rect x="585" y="270" width="30" height="120" rx="15" fill="#16112E"/><circle cx="600" cy="435" r="19" fill="#16112E"/>'+coin(330,420,36)+coin(880,440,36)
    if k=='shield': return f'<path d="M600 150 L790 220 V340 C790 440 710 505 600 545 C490 505 410 440 410 340 V220 Z" fill="{WH}"/><path d="M600 185 L760 243 V340 C760 420 695 475 600 512 Z" fill="#E9E3FF"/><polyline points="520,350 580,410 690,290" fill="none" stroke="{G}" stroke-width="30" stroke-linecap="round" stroke-linejoin="round"/>'
    if k=='ratios': return ''.join(card(x,250,210,200,28,WH)+txt(x+105,320,t,44,'#6B4EF5',800)+txt(x+105,375,s,20,'#5B6070',500)+f'<rect x="{x+35}" y="400" width="{w}" height="14" rx="7" fill="#6B4EF5"/>' for x,t,s,w in [(330,'EPS','lợi nhuận / cổ phiếu',110),(570,'P/E','giá / EPS',80),(810,'ROE','lợi nhuận / vốn',140)])
    if k=='scale': return f'<rect x="590" y="190" width="20" height="300" rx="10" fill="{WH}"/><rect x="450" y="190" width="300" height="16" rx="8" fill="{WH}"/><rect x="520" y="480" width="160" height="22" rx="11" fill="{WH}"/><line x1="470" y1="206" x2="440" y2="330" stroke="{WH}" stroke-width="6"/><line x1="470" y1="206" x2="520" y2="330" stroke="{WH}" stroke-width="6"/><line x1="730" y1="206" x2="700" y2="290" stroke="{WH}" stroke-width="6"/><line x1="730" y1="206" x2="780" y2="290" stroke="{WH}" stroke-width="6"/><path d="M420 330 H540 A60 60 0 0 1 420 330Z" fill="{Y}"/><path d="M680 290 H800 A60 60 0 0 1 680 290Z" fill="{G}"/>'+coin(480,300,24)+txt(740,270,'↗',44,WH,800)
    if k=='board': return card(380,150,440,360,36,'#0E0B1A')+''.join(f'<rect x="410" y="{200+i*52}" width="{w}" height="14" rx="7" fill="{c}" fill-opacity=".8"/>'+txt(790,{0:215,1:267,2:319,3:371,4:423}[i]+8,s,22,c,700,'end') for i,(w,c,s) in enumerate([(120,G,'+2,6%'),(90,R,'-1,1%'),(150,G,'+0,8%'),(100,R,'-0,3%'),(130,G,'+1,9%')]))+txt(600,480,'VN30 · Giá khớp · +/-',16,'#9AA0B4',500)
    if k=='order': return card(360,190,230,260,30,WH)+txt(475,255,'MUA',40,G,800)+txt(475,310,'Giá 20.000',22,'#5B6070',600)+txt(475,345,'KL 100',22,'#5B6070',600)+card(405,380,140,44,22,G)+txt(475,411,'Đặt lệnh',20,WH,700)+card(610,190,230,260,30,WH,.55)+txt(725,255,'BÁN',40,R,800)+txt(725,310,'Giá 21.000',22,'#5B6070',600)+txt(725,345,'KL 100',22,'#5B6070',600)+card(655,380,140,44,22,R)+txt(725,411,'Đặt lệnh',20,WH,700)
    if k=='glossary': return ''.join(card(x,y,150,110,22,WH,o)+txt(x+75,y+68,t,40,'#6B4EF5',800) for x,y,o,t in [(400,190,1,'Aa'),(560,230,.9,'P/E'),(720,190,.8,'ROE'),(440,330,.9,'EPS'),(620,370,1,'T+2'),(780,330,.85,'ATC')])
    if k=='index': return txt(600,230,'1.746,90',96,WH,800)+txt(600,285,'VN-Index · 11/11/2026',26,WH,500,'middle',.7)+f'<path d="M330 470 L420 440 L500 455 L580 395 L660 410 L740 350 L820 365 L880 320 L880 520 L330 520Z" fill="{WH}" fill-opacity=".14"/><polyline points="330,470 420,440 500,455 580,395 660,410 740,350 820,365 880,320" fill="none" stroke="{WH}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>'
    if k=='report': return card(430,140,340,390,28,WH)+''.join(f'<rect x="470" y="{190+i*36}" width="{w}" height="14" rx="7" fill="#D9D3F5"/>' for i,w in enumerate([200,260,230])) +''.join(f'<rect x="{480+i*70}" y="{480-h}" width="44" height="{h}" rx="8" fill="{c}"/>' for i,(h,c) in enumerate([(70,'#CDBFFF'),(110,'#9C82FF'),(160,'#6B4EF5'),(130,'#9C82FF')]))+coin(800,200,44)
    if k=='dividend': return coin(470,230,50)+coin(600,170,50)+coin(730,230,50)+f'<path d="M360 430 C440 380 560 380 600 410 C640 380 760 380 840 430 L840 520 H360Z" fill="{WH}" fill-opacity=".9"/>'+card(520,440,160,60,30,G)+txt(600,482,'5%',34,WH,800)
    if k=='tiles': return ''.join(f'<rect x="{400+i%3*140}" y="{190+i//3*140}" width="120" height="120" rx="26" fill="{c}"/>' for i,c in enumerate([WH,'#CDBFFF',G,'#9C82FF',Y,WH,G,WH,'#CDBFFF']))+txt(840,330,'ETF',60,WH,800,'start')
    if k=='sr': return f'<line x1="330" y1="210" x2="880" y2="210" stroke="{R}" stroke-width="5" stroke-dasharray="14 12"/><line x1="330" y1="450" x2="880" y2="450" stroke="{G}" stroke-width="5" stroke-dasharray="14 12"/>'+txt(895,218,'kháng cự',20,R,700,'start')+txt(895,458,'hỗ trợ',20,G,700,'start')+f'<polyline points="340,430 410,300 470,420 540,260 610,400 690,240 760,380 850,230" fill="none" stroke="{WH}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>'
    if k=='pie': return f'<circle cx="540" cy="330" r="150" fill="{WH}"/><path d="M540 330 L540 180 A150 150 0 0 1 679 387 Z" fill="#6B4EF5"/><path d="M540 330 L679 387 A150 150 0 0 1 430 436 Z" fill="{G}"/><path d="M540 330 L430 436 A150 150 0 0 1 468 205 Z" fill="{Y}"/>'+''.join(card(740,y,200,38,19,WH,.95)+f'<circle cx="765" cy="{y+19}" r="9" fill="{c}"/>'+txt(810,y+27,t,18,'#16112E',600,'start') for y,c,t in [(240,'#6B4EF5','Cổ phiếu'),(295,G,'ETF/Quỹ'),(350,Y,'Dự phòng')])
    if k=='idcard': return card(380,210,300,190,26,WH)+f'<circle cx="445" cy="290" r="34" fill="#CDBFFF"/><rect x="500" y="262" width="150" height="14" rx="7" fill="#D9D3F5"/><rect x="500" y="294" width="110" height="14" rx="7" fill="#D9D3F5"/><rect x="415" y="350" width="220" height="14" rx="7" fill="#EDE9FF"/>'+card(640,270,170,290,34,'#0E0B1A')+f'<circle cx="725" cy="360" r="42" fill="{G}"/><polyline points="703,360 719,376 748,344" fill="none" stroke="{WH}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>'+txt(725,450,'VNeID',24,WH,700)+txt(725,485,'eKYC · 5 phút',16,'#9AA0B4',500)
    return ''
def svg(k,pill,seed=0):
    a,b=GR[pill]
    grid=''.join(f'<line x1="{x}" y1="0" x2="{x}" y2="{H}" stroke="#fff" stroke-opacity=".06"/>' for x in range(0,W,60))+''.join(f'<line x1="0" y1="{y}" x2="{W}" y2="{y}" stroke="#fff" stroke-opacity=".06"/>' for y in range(0,H,60))
    glow=f'<circle cx="{200+seed*70%800}" cy="{120+seed*40%300}" r="260" fill="#fff" fill-opacity=".08"/><circle cx="1050" cy="560" r="300" fill="#000" fill-opacity=".12"/>'
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img"><defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{a}"/><stop offset="1" stop-color="{b}"/></linearGradient></defs><rect width="{W}" height="{H}" fill="url(#g)"/>{grid}{glow}<g>{motif(k)}</g></svg>'
M={'chung-khoan-la-gi-co-phieu-la-gi':('coins',1),'cach-dat-lenh-mua-ban-co-phieu':('order',1),'cach-doc-bang-gia-trong-5-phut':('board',1),'huong-dan-mo-tai-khoan-chung-khoan-ssi':('idcard',5),'thuat-ngu-chung-khoan-co-ban':('glossary',1),'chung-khoan-co-phai-danh-bac':('dice',4),
'pe-eps-roe-la-gi':('ratios',2),'vn-index-la-gi':('index',2),'doc-bao-cao-tai-chinh-co-ban':('report',2),
'co-10-trieu-nen-gui-tiet-kiem-hay-dau-tu':('scale',3),'co-tuc-la-gi':('dividend',3),'etf-la-gi':('tiles',3),
'quan-tri-rui-ro-cho-nguoi-moi':('shield',4),'5-sai-lam-khien-nguoi-moi-mat-tien':('warn',4),'ho-tro-va-khang-cu-la-gi':('sr',4),'quan-ly-danh-muc-dau-tu-cho-nguoi-moi':('pie',5)}
os.makedirs(OUT,exist_ok=True)
for i,(s,(k,p)) in enumerate(M.items()): open(f'{OUT}/art-{s}.svg','w',encoding='utf-8').write(svg(k,p,i))
for n,(k,p) in {1:('coins',1),2:('ratios',2),3:('scale',3),4:('shield',4),5:('board',5)}.items(): open(f'{OUT}/pillar-0{n}.svg','w',encoding='utf-8').write(svg(k,p,n))
open(f'{OUT}/worry-1.svg','w').write(svg('shield',4,1));open(f'{OUT}/worry-2.svg','w').write(svg('glossary',1,2));open(f'{OUT}/worry-3.svg','w').write(svg('warn',2,3))
print('ok')
