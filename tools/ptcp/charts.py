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
ax.axhspan(8700,8850,color=BLUE,alpha=0.14); ax.text(1,8420,'HỖ TRỢ: đáy 26–27/11 · 8.700–8.850',color=BLUE,fontsize=15,fontweight='bold')
ax.axhspan(10250,10550,color=ORG,alpha=0.12); ax.text(19,11650,'KHÁNG CỰ: vùng đi ngang tháng 11 · 10.250–10.550',color=ORG,fontsize=14,fontweight='bold')
ax.axhline(10000,color=MUTED,lw=1.3,ls='--'); ax.text(22,9800,'Giá chào bán thêm: 10.000đ',color=MUTED,fontsize=13)
ax.annotate('Giá hiện tại\n10.300',xy=(n-1,10300),xytext=(n-8,12350),fontsize=15,color=INK,fontweight='bold',arrowprops=dict(arrowstyle='->',color=INK))
i26=D.index('26/11')
ax.annotate('Đáy 3 tháng\n8.850 (26/11)',xy=(i26,8800),xytext=(i26-20,8950),fontsize=14,color=DN,fontweight='bold',arrowprops=dict(arrowstyle='->',color=DN))
ax.set_ylim(8250,13500); style(ax); ax.yaxis.set_major_formatter(fmt)
ax.set_xticks(range(0,n,10)); ax.set_xticklabels(D[::10])
plt.tight_layout(); plt.savefig('c_pa.png',transparent=False,facecolor='white')
# 2 volume
TOPV=45
fig,ax=plt.subplots(figsize=(9.6,5.6),dpi=100)
cols=['#C9CED6']*n; i27=D.index('27/11'); cols[i27-1]=DN
for k in range(i27,n): cols[k]=BLUE
vm=[v/1e6 for v in V]
ax.bar(range(n),[min(v,TOPV) for v in vm],width=0.66,color=cols)
big=[f'{D[k]}: {v:.1f}tr'.replace('.',',') for k,v in enumerate(vm) if v>TOPV]
ax.text(n-1,TOPV+1.2,'Cột bị cắt: '+' · '.join(big),fontsize=13,color=MUTED,ha='right')
ax.axhline(15.79,color=INK,lw=1.5,ls='--'); ax.text(n-7.6,17.0,'TB 20 phiên đến 26/11: 15,8 triệu cp',fontsize=14,color=INK,ha='right',bbox=dict(facecolor='white',edgecolor='none',pad=2))
ax.text(n-1,31,'5 phiên hồi phục\nTB 11,1 triệu cp/phiên\n(~0,7 lần TB 20 phiên)',fontsize=15,color=BLUE,fontweight='bold',ha='right',va='top',bbox=dict(facecolor='white',edgecolor='none',pad=3))
style(ax); ax.set_ylabel('triệu cổ phiếu',color=MUTED,fontsize=14); ax.set_ylim(0,TOPV+4)
ax.set_xticks(range(0,n,10)); ax.set_xticklabels(D[::10])
plt.tight_layout(); plt.savefig('c_vol.png',facecolor='white')
# 3 financials quarterly NPAT co dong cong ty me (Q3/25 khong co so lieu tren SSI)
q=['Q1/25','Q2/25','Q3/25','Q4/25','Q1/26','Q2/26','Q3/26']; p=[-443.3,-160.6,None,3225.9,901.2,968.9,1118.7]
fig,ax=plt.subplots(figsize=(9.6,5.2),dpi=100)
hv=[v if v is not None else 0 for v in p]
colors=[(DN if (v or 0)<0 else ('#C9CED6' if k<4 else BLUE)) for k,v in enumerate(p)]
b=ax.bar(q,hv,width=0.6,color=colors)
for k,(r,v) in enumerate(zip(b,p)):
    x=r.get_x()+r.get_width()/2
    if v is None: ax.text(x,120,'chưa có\nsố liệu',ha='center',fontsize=13,color=MUTED); continue
    t=f'{v:,.0f}'.replace(',','.').replace('-','−')
    ax.text(x,v+60 if v>=0 else v-60,t,ha='center',va='bottom' if v>=0 else 'top',fontsize=15,color=INK)
ax.axhline(0,color='#9AA4B8',lw=1)
style(ax); ax.set_ylabel('tỷ đồng',color=MUTED,fontsize=14); ax.set_ylim(-800,3700); ax.yaxis.set_major_formatter(fmt)
plt.tight_layout(); plt.savefig('c_fin.png',facecolor='white')
