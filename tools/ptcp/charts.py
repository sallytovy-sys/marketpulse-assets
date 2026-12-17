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
i09=D.index('09/12'); i02=D.index('02/11'); i26=D.index('26/11')
ax.axhspan(15000,16000,xmin=0.5,color=ORG,alpha=0.18)
ax.text(i02-1,20300,'Vùng cản đầu tháng 11:\n15.000–16.000',color=ORG,fontsize=15,fontweight='bold')
ax.axhspan(10700,12950,xmin=0.72,color=BLUE,alpha=0.14)
ax.text(i02-25,11500,'Vùng đáy 26/11–10/12:\n10.700–12.950',color=BLUE,fontsize=15,fontweight='bold')
ax.annotate('Giá hiện tại\n14.800',xy=(n-1,15500),xytext=(n-11,25500),fontsize=15,color=INK,fontweight='bold',arrowprops=dict(arrowstyle='->',color=INK))
ax.annotate('Đáy 3 tháng (đóng cửa): 11.050 (09/12)',xy=(i09,10600),xytext=(i09-38,8200),fontsize=14,color=DN,fontweight='bold',arrowprops=dict(arrowstyle='->',color=DN))
ax.set_ylim(7000,39500); style(ax); ax.yaxis.set_major_formatter(fmt)
ax.set_xticks(range(0,n,10)); ax.set_xticklabels(D[::10])
plt.tight_layout(); plt.savefig('c_pa.png',transparent=False,facecolor='white')
# 2 volume
fig,ax=plt.subplots(figsize=(9.6,5.6),dpi=100)
cols=['#C9CED6']*n; i11=D.index('11/12')
for k in range(i11,n): cols[k]=BLUE
vm=[v/1e6 for v in V]
ax.bar(range(n),vm,width=0.66,color=cols)
ax.axhline(6.579,color=INK,lw=1.5,ls='--'); ax.text(n-0.5,29.5,'- - TB 20 phiên đến 10/12:\n6,58 triệu cp',fontsize=14,color=INK,ha='right')
ax.text(n-0.5,74,'5 phiên từ 11/12 đến 17/12\nTB 15,25 triệu cp/phiên (~2,3 lần)\n17/12: 20,84 triệu cp, cao nhất từ 23/10',fontsize=15,color=BLUE,fontweight='bold',va='top',ha='right',bbox=dict(facecolor='white',edgecolor='none',pad=3))
ax.annotate('02/10: 76,1 triệu',xy=(D.index('02/10')+0.6,74),xytext=(D.index('02/10')+2,76.5),fontsize=13,color=MUTED)
style(ax); ax.set_ylabel('triệu cổ phiếu',color=MUTED,fontsize=14); ax.set_ylim(0,82)
ax.set_xticks(range(0,n,10)); ax.set_xticklabels(D[::10])
plt.tight_layout(); plt.savefig('c_vol.png',facecolor='white')
# 3 financials quarterly NPAT co dong cong ty me
q=['Q1/25','Q2/25','Q3/25','Q4/25','Q1/26','Q2/26','Q3/26']; p=[677.7,437.0,495.7,1218.1,1467.4,-738.9,-256.9]
fig,ax=plt.subplots(figsize=(9.6,5.2),dpi=100)
colors=['#C9CED6' if k<4 else (BLUE if p[k]>0 else DN) for k in range(7)]
b=ax.bar(q,p,width=0.6,color=colors)
for r,v in zip(b,p):
    ax.text(r.get_x()+r.get_width()/2,v+(25 if v>0 else -25),f'{v:,.0f}'.replace(',','.').replace('-','−'),ha='center',va='bottom' if v>0 else 'top',fontsize=15,color=INK)
ax.axhline(0,color='#9AA0A8',lw=1.2)
style(ax); ax.set_ylabel('tỷ đồng',color=MUTED,fontsize=14); ax.set_ylim(-950,1700); ax.yaxis.set_major_formatter(fmt)
plt.tight_layout(); plt.savefig('c_fin.png',facecolor='white')
