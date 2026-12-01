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
ax.axhspan(10000,10450,color=BLUE,alpha=0.10); ax.text(1,9720,'HỖ TRỢ: nền tháng 10 · 10.000–10.450',color=BLUE,fontsize=15,fontweight='bold')
ax.axhspan(12500,13300,color=ORG,alpha=0.12); ax.text(1,13380,'KHÁNG CỰ: vùng đỉnh tháng 11 · 12.500–13.300',color=ORG,fontsize=15,fontweight='bold')
ax.annotate('Giá hiện tại\n10.800',xy=(n-1,10800),xytext=(n-11,9800),fontsize=15,color=INK,fontweight='bold',arrowprops=dict(arrowstyle='->',color=INK))
ax.annotate('2 phiên giảm sàn\n25–26/11',xy=(n-4,11500),xytext=(n-24,10620),fontsize=14,color=DN,fontweight='bold',arrowprops=dict(arrowstyle='->',color=DN))
ax.set_ylim(9500,13800); style(ax); ax.yaxis.set_major_formatter(fmt)
ax.set_xticks(range(0,n,10)); ax.set_xticklabels(D[::10])
plt.tight_layout(); plt.savefig('c_pa.png',transparent=False,facecolor='white')
# 2 volume
fig,ax=plt.subplots(figsize=(9.6,5.6),dpi=100)
cols=['#C9CED6']*n; i25=D.index('25/11'); cols[i25]=DN; cols[i25+1]=DN
for k in range(i25+2,n): cols[k]=BLUE
ax.bar(range(n),[v/1e6 for v in V],width=0.66,color=cols)
ax.axhline(3.32,color=INK,lw=1.5,ls='--'); ax.text(1,3.55,'TB 20 phiên trước đợt giảm: 3,32 triệu cp',fontsize=14,color=INK)
ax.text(n-6,7.6,'26/11: 7,35 triệu cp\n(gấp 2,2 lần, cao nhất 3 tháng)',fontsize=15,color=DN,fontweight='bold',ha='right',va='top')
ax.text(1,1.6,'Tháng 9: TB ~0,93 triệu cp',fontsize=13,color=MUTED,ha='left')
style(ax); ax.set_ylabel('triệu cổ phiếu',color=MUTED,fontsize=14); ax.set_ylim(0,8.2)
ax.set_xticks(range(0,n,10)); ax.set_xticklabels(D[::10])
plt.tight_layout(); plt.savefig('c_vol.png',facecolor='white')
# 3 financials quarterly NPAT (co dong cong ty me), Q3/25 dot bien -> cat cot
q=['Q1/25','Q2/25','Q3/25','Q4/25','Q1/26','Q2/26','Q3/26']; p=[13.6,57.9,537.9,29.7,57.4,43.2,62.6]
TOP=150
fig,ax=plt.subplots(figsize=(9.6,5.2),dpi=100)
b=ax.bar(q,[min(v,TOP) for v in p],width=0.6,color=['#C9CED6']*4+[BLUE]*3)
b[2].set_color('#9AA4B8'); b[2].set_hatch('//'); b[2].set_edgecolor('white')
for r,v in zip(b,p):
    y=min(v,TOP); t=f'{v:,.1f}'.replace(',','X').replace('.',',').replace('X','.')
    ax.text(r.get_x()+r.get_width()/2,y+3,t+(' (đột biến)' if v>TOP else ''),ha='center',fontsize=15 if v<=TOP else 14,color=INK,fontweight='bold' if v>TOP else 'normal')
style(ax); ax.set_ylabel('tỷ đồng',color=MUTED,fontsize=14); ax.set_ylim(0,TOP+22)
plt.tight_layout(); plt.savefig('c_fin.png',facecolor='white')
