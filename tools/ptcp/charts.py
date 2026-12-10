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
    ax.vlines(i,L[i],H[i],color=col,lw=1.4); ax.bar(i,max(abs(C[i]-O[i]),120),bottom=min(O[i],C[i]),width=0.62,color=col)
i27=D.index('27/11'); i07=D.index('07/12')
ax.axhspan(92000,96100,xmin=0.45,color=BLUE,alpha=0.14)
ax.text(i27-14,89200,'NỀN 27/11–07/12 · 92.000–96.100',color=BLUE,fontsize=15,fontweight='bold')
ax.axhline(97500,color=ORG,lw=1.6,ls='--'); ax.text(1,98400,'Đỉnh cũ 25/11: 97.000–97.500',color=ORG,fontsize=15,fontweight='bold')
ax.annotate('Giá hiện tại\n103.100',xy=(n-1,103100),xytext=(n-17,101500),fontsize=15,color=INK,fontweight='bold',arrowprops=dict(arrowstyle='->',color=INK))
i14=D.index('14/10')
ax.annotate('Đáy 3 tháng\n76.000 (14/10)',xy=(i14,75500),xytext=(i14+5,73600),fontsize=14,color=DN,fontweight='bold',arrowprops=dict(arrowstyle='->',color=DN))
ax.set_ylim(72000,106500); style(ax); ax.yaxis.set_major_formatter(fmt)
ax.set_xticks(range(0,n,10)); ax.set_xticklabels(D[::10])
plt.tight_layout(); plt.savefig('c_pa.png',transparent=False,facecolor='white')
# 2 volume
TOPV=2.0
fig,ax=plt.subplots(figsize=(9.6,5.6),dpi=100)
cols=['#C9CED6']*n; i08=D.index('08/12')
for k in range(i08,n): cols[k]=BLUE
vm=[v/1e6 for v in V]
ax.bar(range(n),[min(v,TOPV) for v in vm],width=0.66,color=cols)
big=[f'{D[k]}: {v:.2f}tr'.replace('.',',') for k,v in enumerate(vm) if v>TOPV]
ax.text(7,TOPV+0.06,'Cột bị cắt: '+' · '.join(big),fontsize=13,color=MUTED,ha='left')
ax.axhline(0.5617,color=INK,lw=1.5,ls='--'); ax.text(n-1,1.36,'- - TB 20 phiên đến 07/12: 0,56 triệu cp',fontsize=14,color=INK,ha='right')
ax.text(n-1,1.98,'3 phiên tăng 08–10/12\nTB 0,79 triệu cp/phiên (~1,4 lần)\n10/12: 1,03 triệu cp (~1,8 lần)',fontsize=15,color=BLUE,fontweight='bold',ha='right',va='top',bbox=dict(facecolor='white',edgecolor='none',pad=3))
style(ax); ax.set_ylabel('triệu cổ phiếu',color=MUTED,fontsize=14); ax.set_ylim(0,TOPV+0.2)
ax.set_xticks(range(0,n,10)); ax.set_xticklabels(D[::10])
plt.tight_layout(); plt.savefig('c_vol.png',facecolor='white')
# 3 financials quarterly NPAT co dong cong ty me
q=['Q1/25','Q2/25','Q3/25','Q4/25','Q1/26','Q2/26','Q3/26']; p=[90.3,168.4,169.3,673.6,1508.1,671.9,648.5]
fig,ax=plt.subplots(figsize=(9.6,5.2),dpi=100)
colors=['#C9CED6' if k<4 else BLUE for k in range(7)]
b=ax.bar(q,p,width=0.6,color=colors)
for r,v in zip(b,p):
    ax.text(r.get_x()+r.get_width()/2,v+30,f'{v:,.0f}'.replace(',','.'),ha='center',va='bottom',fontsize=15,color=INK)
ax.text(4,1508.1+150,'gồm lợi nhuận khác lớn',ha='center',fontsize=12,color=MUTED)
style(ax); ax.set_ylabel('tỷ đồng',color=MUTED,fontsize=14); ax.set_ylim(0,1850); ax.yaxis.set_major_formatter(fmt)
plt.tight_layout(); plt.savefig('c_fin.png',facecolor='white')
