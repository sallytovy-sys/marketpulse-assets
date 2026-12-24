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
    ax.vlines(i,L[i],H[i],color=col,lw=1.4); ax.bar(i,max(abs(C[i]-O[i]),160),bottom=min(O[i],C[i]),width=0.62,color=col)
i23=D.index('23/10'); i27=D.index('27/11'); i21=D.index('21/12')
ax.axhspan(11600,12700,xmin=(i27+0.5)/(n+0.5),xmax=(n-5)/(n+0.5),color=ORG,alpha=0.18)
ax.annotate('Nền giá 27/11–18/12: 11.600–12.700\n(thủng xuống ngày 21/12)',xy=(i27+2,11600),xytext=(8,10900),color=ORG,fontsize=15,fontweight='bold',arrowprops=dict(arrowstyle='->',color=ORG))
ax.axhline(10000,color=BLUE,lw=1.6,ls='--')
ax.text(1,9650,'Giá chào bán quyền mua: 10.000',color=BLUE,fontsize=15,fontweight='bold',va='top')
ax.annotate('Đóng cửa 24/12\n10.300',xy=(n-1,10250),xytext=(n-13,9050),fontsize=15,color=DN,fontweight='bold',arrowprops=dict(arrowstyle='->',color=DN))
ax.annotate('Đỉnh đóng cửa 3 tháng: 15.100 (23/10)',xy=(i23,15550),xytext=(i23+3,16050),fontsize=14,color=INK,fontweight='bold',arrowprops=dict(arrowstyle='->',color=INK))
ax.set_xlim(-1,n+0.5); ax.set_ylim(8600,16700); style(ax); ax.yaxis.set_major_formatter(fmt)
ax.set_xticks(range(0,n,10)); ax.set_xticklabels(D[::10])
plt.tight_layout(); plt.savefig('c_pa.png',transparent=False,facecolor='white')
# 2 volume
fig,ax=plt.subplots(figsize=(9.6,5.6),dpi=100)
cols=['#C9CED6']*n; i21=D.index('21/12')
for k in range(n-5,n): cols[k]=BLUE
vm=[v/1e6 for v in V]
ax.bar(range(n),vm,width=0.66,color=cols)
ax.hlines(4.658,0,D.index('17/12')+0.4,color=INK,lw=1.5,ls='--'); ax.text(D.index('17/12')-1,1.0,'TB 20 phiên đến 17/12: 4,66 triệu cp',fontsize=13,color=INK,ha='right',bbox=dict(facecolor='white',edgecolor='none',pad=2))
ax.annotate('21/12: 11,94 triệu cp\n(~2,6 lần TB20)',xy=(i21,12.2),xytext=(i21-17,17.5),fontsize=14,color=BLUE,fontweight='bold',arrowprops=dict(arrowstyle='->',color=BLUE))
ax.text(n-0.5,29.5,'5 phiên 18/12–24/12\nTB 7,13 triệu cp/phiên (~1,5 lần)',fontsize=15,color=BLUE,fontweight='bold',va='top',ha='right',bbox=dict(facecolor='white',edgecolor='none',pad=3))
ax.annotate('23/10: 27,1 triệu',xy=(D.index('23/10'),27.1),xytext=(D.index('23/10')+1.2,27.6),fontsize=13,color=MUTED)
style(ax); ax.set_ylabel('triệu cổ phiếu',color=MUTED,fontsize=14); ax.set_ylim(0,31)
ax.set_xticks(range(0,n,10)); ax.set_xticklabels(D[::10])
plt.tight_layout(); plt.savefig('c_vol.png',facecolor='white')
# 3 financials quarterly NPAT co dong cong ty me
q=['Q1/25','Q2/25','Q3/25','Q4/25','Q1/26','Q2/26','Q3/26']; p=[80.6,116.2,79.0,65.1,13.4,185.8,-9.4]
fig,ax=plt.subplots(figsize=(9.6,5.2),dpi=100)
colors=['#C9CED6' if k<4 else (BLUE if p[k]>0 else DN) for k in range(7)]
b=ax.bar(q,p,width=0.6,color=colors)
for r,v in zip(b,p):
    ax.text(r.get_x()+r.get_width()/2,v+(4 if v>0 else -4),f'{v:,.1f}'.replace('.',',').replace('-','−'),ha='center',va='bottom' if v>0 else 'top',fontsize=15,color=INK)
ax.axhline(0,color='#9AA0A8',lw=1.2)
style(ax); ax.set_ylabel('tỷ đồng',color=MUTED,fontsize=14); ax.set_ylim(-45,215); ax.yaxis.set_major_formatter(fmt)
plt.tight_layout(); plt.savefig('c_fin.png',facecolor='white')
