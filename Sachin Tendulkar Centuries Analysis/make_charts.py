"""
Draws the two summary charts in this folder (light and dark versions)
from Sachin_Tendulkar_Centuries.csv.  Run:  python make_charts.py
"""
import pandas as pd, matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
D=''  # run from this folder
s=pd.read_csv(D+'Sachin_Tendulkar_Centuries.csv')
s['d']=pd.to_datetime(s.Date,dayfirst=True,format='mixed')
s['yr']=s.d.dt.year
def pal(dark):
    if dark: return dict(bg='#0d1117',fg='#e6edf3',mu='#8b949e',gr='#30363d',b='#58a6ff',o='#ff7b54')
    return dict(bg='#ffffff',fg='#1f2328',mu='#59636e',gr='#d1d9e0',b='#0969da',o='#e8590c')
def run(dark):
    p=pal(dark)
    plt.rcParams.update({'figure.facecolor':p['bg'],'axes.facecolor':p['bg'],'savefig.facecolor':p['bg'],'text.color':p['fg'],'axes.labelcolor':p['fg'],'xtick.color':p['mu'],'ytick.color':p['mu'],'axes.edgecolor':p['gr'],'axes.spines.top':False,'axes.spines.right':False,'font.size':10})
    sfx='_dark' if dark else ''
    fig,ax=plt.subplots(1,2,figsize=(11,4.2),gridspec_kw={'width_ratios':[1.1,1]})
    v=s.Against.value_counts().head(8)[::-1]
    ax[0].barh(v.index,v.values,color=p['b']); ax[0].set_title('Centuries against each team (top 8)',loc='left',color=p['fg'])
    for i,x in enumerate(v.values): ax[0].text(x+.3,i,str(x),va='center',color=p['fg'],fontsize=9)
    ax[0].set_xticks([])
    y=s.groupby('yr').size()
    ax[1].bar(y.index,y.values,color=p['o']); ax[1].set_title('Centuries per year',loc='left',color=p['fg'])
    ax[1].set_yticks(range(0,max(y)+1,2)); ax[1].grid(axis='y',color=p['gr'],lw=.6); ax[1].set_axisbelow(True)
    plt.tight_layout(); plt.savefig(D+f'centuries_overview{sfx}.png',dpi=140); plt.close()
    fig,ax=plt.subplots(1,3,figsize=(11,3.6))
    g=s.groupby('Type of Match')
    avg=g.Score.mean().round(1); win=g.apply(lambda x:(x.Result=='Won').mean()*100).round(1)
    ax[0].bar(avg.index,avg.values,color=[p['b'],p['o']]); ax[0].set_title('Average century score',loc='left',color=p['fg'])
    for i,x in enumerate(avg.values): ax[0].text(i,x+2,f'{x:g}',ha='center',color=p['fg'])
    ax[1].bar(win.index,win.values,color=[p['b'],p['o']]); ax[1].set_title('Team won (%)',loc='left',color=p['fg'])
    for i,x in enumerate(win.values): ax[1].text(i,x+1.5,f'{x:g}%',ha='center',color=p['fg'])
    h=s['H/A/N'].value_counts()
    ax[2].bar(h.index,h.values,color=p['b']); ax[2].set_title('Home / Away / Neutral',loc='left',color=p['fg'])
    for i,x in enumerate(h.values): ax[2].text(i,x+.7,str(x),ha='center',color=p['fg'])
    for a in ax: a.set_yticks([])
    plt.tight_layout(); plt.savefig(D+f'format_comparison{sfx}.png',dpi=140); plt.close()
run(False); run(True)
