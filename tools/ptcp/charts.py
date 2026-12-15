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
    ax.vlines(i,L[i],H[i],color=col,lw=1.4); ax.bar(i,max(abs(C[i]-O[i]),40),bottom=min(O[i],C[i]),width=0.62,color=col)
i07=D.index('07/12'); i26=D.index('26/11'); i22=D.index('22/09')
ax.axhspan(19200,20750,xmin=0.5,color=BLUE,alpha=0.14)
ax.text(i26-21,21050,'Vùng 07–09/12: 19.200–20.750',color=BLUE,fontsize=15,fontweight='bold')
ax.axhline(23700,color=ORG,lw=1.6,ls='--'); ax.text(i22+1,23950,'Đỉnh cũ 22/09: 23.700',color=ORG,fontsize=15,fontweight='bold')
ax.annotate('Giá hiện tại\n24.250',xy=(n-1,24300),xytext=(n-19,24300),fontsize=15,color=INK,fontweight='bold',arrowprops=dict(arrowstyle='->',color=INK))
ax.annotate('Đáy 3 tháng (đóng cửa)\n15.900 (26/11)',xy=(i26,15700),xytext=(i26-27,15000),fontsize=14,color=DN,fontweight='bold',arrowprops=dict(arrowstyle='->',color=DN))
ax.set_ylim(14500,25700); style(ax); ax.yaxis.set_major_formatter(fmt)
ax.set_xticks(range(0,n,10)); ax.set_xticklabels(D[::10])
plt.tight_layout(); plt.savefig('c_pa.png',transparent=False,facecolor='white')
# 2 volume
fig,ax=plt.subplots(figsize=(9.6,5.6),dpi=100)
cols=['#C9CED6']*n; i30=D.index('30/11')
for k in range(i30,n): cols[k]=BLUE
vm=[v/1e6 for v in V]
ax.bar(range(n),vm,width=0.66,color=cols)
ax.axhline(0.2801,color=INK,lw=1.5,ls='--'); ax.text(1,0.85,'- - TB 20 phiên đến 27/11: 0,28 triệu cp',fontsize=14,color=INK)
ax.text(1,2.62,'12 phiên từ 30/11 đến 15/12\nTB 1,50 triệu cp/phiên (~5,4 lần)\n15/12: 2,56 triệu cp, cao nhất 3 tháng',fontsize=15,color=BLUE,fontweight='bold',va='top',bbox=dict(facecolor='white',edgecolor='none',pad=3))
style(ax); ax.set_ylabel('triệu cổ phiếu',color=MUTED,fontsize=14); ax.set_ylim(0,2.8)
ax.set_xticks(range(0,n,10)); ax.set_xticklabels(D[::10])
plt.tight_layout(); plt.savefig('c_vol.png',facecolor='white')
# 3 financials quarterly NPAT co dong cong ty me
q=['Q1/25','Q2/25','Q3/25','Q4/25','Q1/26','Q2/26','Q3/26']; p=[79.97,94.15,89.99,134.50,94.353,75.07,88.94]
fig,ax=plt.subplots(figsize=(9.6,5.2),dpi=100)
colors=['#C9CED6' if k<4 else BLUE for k in range(7)]
b=ax.bar(q,p,width=0.6,color=colors)
for r,v in zip(b,p):
    ax.text(r.get_x()+r.get_width()/2,v+2,f'{v:.1f}'.replace('.',','),ha='center',va='bottom',fontsize=15,color=INK)
style(ax); ax.set_ylabel('tỷ đồng',color=MUTED,fontsize=14); ax.set_ylim(0,155); ax.yaxis.set_major_formatter(fmt)
plt.tight_layout(); plt.savefig('c_fin.png',facecolor='white')
