import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt, os
from matplotlib import font_manager as fm
for f in os.listdir(os.path.expanduser('~/.fonts')): fm.fontManager.addfont(os.path.expanduser('~/.fonts/'+f))
plt.rcParams['font.family']='Be Vietnam Pro'
from data import *
UP,DN,INK,MUTED,BLUE,ORG='#16A34A','#DC2626','#1F2328','#6B7280','#1D5FD1','#E85D00'
def style(a):
    a.spines[['top','right']].set_visible(False); a.spines[['left','bottom']].set_color('#D0D4DA')
    a.tick_params(colors=MUTED,labelsize=15); a.grid(axis='y',color='#EEF0F3'); a.set_axisbelow(True)
fmt=matplotlib.ticker.FuncFormatter(lambda x,_:f'{x:,.0f}'.replace(',','.'))
n=len(D)
# 1 price action
fig,ax=plt.subplots(figsize=(9.6,6.4),dpi=100)
for i in range(n):
    col=UP if C[i]>=O[i] else DN
    ax.vlines(i,L[i],H[i],color=col,lw=1.4); ax.bar(i,max(abs(C[i]-O[i]),15),bottom=min(O[i],C[i]),width=0.62,color=col)
ax.axhspan(10100,10450,color=BLUE,alpha=0.10); ax.text(1,10150,'HỖ TRỢ: vùng tích lũy 10.100–10.450',color=BLUE,fontsize=15,fontweight='bold')
ax.axhspan(12800,13200,color=ORG,alpha=0.12); ax.text(1,13230,'KHÁNG CỰ: đỉnh tháng 9 · 12.800–13.200',color=ORG,fontsize=15,fontweight='bold')
ax.annotate('Giá hiện tại\n13.000',xy=(n-1,13000),xytext=(n-15,12350),fontsize=15,color=INK,fontweight='bold',arrowprops=dict(arrowstyle='->',color=INK))
ax.set_ylim(9900,13550); style(ax); ax.yaxis.set_major_formatter(fmt)
ax.set_xticks(range(0,n,10)); ax.set_xticklabels(D[::10])
plt.tight_layout(); plt.savefig('c_pa.png',transparent=False,facecolor='white')
# 2 volume
fig,ax=plt.subplots(figsize=(9.6,5.6),dpi=100)
ax.bar(range(n),[v/1e6 for v in V],width=0.66,color=['#C9CED6']*(n-4)+[BLUE]*4)
ax.axhline(0.167,color=INK,lw=1.5,ls='--'); ax.text(1,0.27,'TB tháng 11 (trước đợt tăng): ~0,17 triệu cp/phiên',fontsize=14,color=INK)
ax.text(n-5,2.95,'4 phiên gần nhất\n~2,3 triệu cp/phiên\n(gấp ~14 lần)',fontsize=15,color=BLUE,fontweight='bold',ha='right',va='top')
ax.text(15,1.55,'18/9: 1,42tr cp\nđỉnh khối lượng cũ',fontsize=13,color=MUTED,ha='left')
style(ax); ax.set_ylabel('triệu cổ phiếu',color=MUTED,fontsize=14)
ax.set_xticks(range(0,n,10)); ax.set_xticklabels(D[::10])
plt.tight_layout(); plt.savefig('c_vol.png',facecolor='white')
# 3 financials quarterly NPAT
q=['Q1/25','Q2/25','Q3/25','Q4/25','Q1/26','Q2/26','Q3/26']; p=[284.7,451.5,491.9,628.2,416.8,522.7,429.0]
fig,ax=plt.subplots(figsize=(9.6,5.6),dpi=100)
b=ax.bar(q,p,width=0.6,color=['#C9CED6']*4+[BLUE]*3)
for r,v in zip(b,p): ax.text(r.get_x()+r.get_width()/2,v+12,f'{v:,.0f}'.replace(',','.'),ha='center',fontsize=15,color=INK)
style(ax); ax.set_ylabel('tỷ đồng',color=MUTED,fontsize=14); ax.set_ylim(0,720)
plt.tight_layout(); plt.savefig('c_fin.png',facecolor='white')
