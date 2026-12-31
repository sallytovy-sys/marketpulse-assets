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
    col=UP if (C[i]>O[i] or (C[i]==O[i] and (i==0 or C[i]>=C[i-1]))) else DN
    ax.vlines(i,L[i],H[i],color=col,lw=1.4); ax.bar(i,max(abs(C[i]-O[i]),40),bottom=min(O[i],C[i]),width=0.62,color=col)
i27=D.index('27/11'); i28=D.index('28/12'); i05=D.index('05/10')
ax.axhspan(10700,11650,xmin=(i27+1-0.5)/(n+1.5),xmax=(i28+1+0.5)/(n+1.5),color=ORG,alpha=0.18)
ax.annotate('Vùng đi ngang 27/11–28/12:\n10.700–11.650',xy=(i27+8,11700),xytext=(i27-22,13150),color=ORG,fontsize=15,fontweight='bold',arrowprops=dict(arrowstyle='->',color=ORG))
ax.axhline(10000,color=BLUE,lw=1.6,ls='--')
ax.text(1,9800,'Giá chào bán quyền mua: 10.000',color=BLUE,fontsize=15,fontweight='bold',va='top')
ax.annotate('3 phiên trần\n29–31/12\nĐóng cửa 13.450',xy=(n-1,13500),xytext=(n-15,14350),fontsize=15,color=UP,fontweight='bold',arrowprops=dict(arrowstyle='->',color=UP))
ax.annotate('05/10: 13.601',xy=(i05,13700),xytext=(i05+3,14700),fontsize=14,color=INK,fontweight='bold',arrowprops=dict(arrowstyle='->',color=INK))
ax.set_xlim(-1,n+0.5); ax.set_ylim(9200,15300); style(ax); ax.yaxis.set_major_formatter(fmt)
ax.set_xticks(range(0,n,10)); ax.set_xticklabels(D[::10])
plt.tight_layout(); plt.savefig('c_pa.png',transparent=False,facecolor='white')
# 2 volume
fig,ax=plt.subplots(figsize=(9.6,5.6),dpi=100)
cols=['#C9CED6']*n
for k in range(n-6,n): cols[k]=BLUE
vm=[v/1e6 for v in V]
ax.bar(range(n),vm,width=0.66,color=cols)
i23=D.index('23/12'); i29=D.index('29/12')
ax.text(i23-1,3.2,'TB 20 phiên đến 23/12: ~15.800 cp/phiên\n(~0,18 tỷ đồng/phiên)',fontsize=14,color=INK,ha='right',bbox=dict(facecolor='white',edgecolor='none',pad=2))
ax.annotate('29/12: 17,47 triệu cp\n(~196 tỷ đồng)',xy=(i29,17.6),xytext=(i29-24,15.5),fontsize=15,color=BLUE,fontweight='bold',arrowprops=dict(arrowstyle='->',color=BLUE))
ax.annotate('24/12 và 25/12: mỗi phiên ~11,4 triệu cp\n(giá đi ngang 11.200)',xy=(D.index('24/12'),11.6),xytext=(D.index('24/12')-34,10.2),fontsize=13,color=MUTED,arrowprops=dict(arrowstyle='->',color=MUTED))
style(ax); ax.set_ylabel('triệu cổ phiếu',color=MUTED,fontsize=14); ax.set_ylim(0,20)
ax.set_xticks(range(0,n,10)); ax.set_xticklabels(D[::10])
plt.tight_layout(); plt.savefig('c_vol.png',facecolor='white')
# 3 financials quarterly NPAT co dong cong ty me
q=['Q1/25','Q2/25','Q3/25','Q4/25','Q1/26','Q2/26','Q3/26']; p=[198.2,211.7,280.2,519.6,131.4,619.3,299.3]
fig,ax=plt.subplots(figsize=(9.6,5.2),dpi=100)
colors=['#C9CED6' if k<4 else BLUE for k in range(7)]
b=ax.bar(q,p,width=0.6,color=colors)
for r,v in zip(b,p):
    ax.text(r.get_x()+r.get_width()/2,v+10,f'{v:,.1f}'.replace('.',','),ha='center',va='bottom',fontsize=15,color=INK)
style(ax); ax.set_ylabel('tỷ đồng',color=MUTED,fontsize=14); ax.set_ylim(0,700); ax.yaxis.set_major_formatter(fmt)
plt.tight_layout(); plt.savefig('c_fin.png',facecolor='white')
