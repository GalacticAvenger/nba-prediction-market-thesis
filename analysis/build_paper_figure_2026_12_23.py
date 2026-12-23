"""Figure 1 of the short paper: every NBA estimate with its 95% interval.

Uses saved outputs only. The "fixed start window" in the paper is the window
called "Knowable" in the saved files, which store payoff minus price, so the
sign is flipped here. Run from the repository root:
python analysis/build_paper_figure_2026_12_23.py
"""
import csv,json,matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt
plt.rcParams.update({'font.family':'serif','font.serif':['Liberation Serif','Times New Roman','DejaVu Serif'],'font.size':9.5})
R=''
v={(r['group'],r['estimator'],r['window']):r for r in csv.DictReader(open(R+'figures/thesis/figure3_estimates_and_intervals.csv'))}
def g(k):
  r=v[k];return [float(r['estimate_pp']),float(r['ci95_low_pp']),float(r['ci95_high_pp']),float(r['simulation_mean_pp']) if r['simulation_mean_pp'] else None]
K={}
for r in csv.DictReader(open(R+'data/interim/phase5/phase5_residual_outcome_estimators.csv')):
  if (r['venue'],r['window'],r['band'],r['cell_family'])==('Kalshi','Knowable','0.05–0.20','overall'):
    lo,hi=json.loads(r['ci95']);K[r['estimator']]=[-100*float(r['estimate']),-100*hi,-100*lo,None]
F='final five regulation minutes'
rows=[('Known at the time of the trade',None),
('Pooled, full game',g(('1','pooled trades','full game'))),('Pooled, final five minutes',g(('1','pooled trades',F))),('Pooled, fixed start window',K['trade-weighted']),
('First trade, full game',g(('1','first trade per game','full game'))),('First trade, final five minutes',g(('1','first trade per game',F))),('First trade, fixed start window',K['first-entry']),
('Fixed clock, final five minutes',g(('1','fixed clock sampling',F))),
('Equal game weight',None),('Full game',g(('2','equal game weight','full game'))),('Final five minutes',g(('2','equal game weight',F))),('Fixed start window',K['game-weighted']),
('Counted back from the last play',None),('Pooled',g(('3','pooled trades','retrospective window'))),('Equal game weight',g(('3','equal game weight','retrospective window')))]
f,a=plt.subplots(figsize=(6.2,3.45));y=0;t=[];l=[]
for n,d in rows:
  if d is None:
    if y: a.axhline(y-.5+.05,color='.8',lw=.6)
    a.text(-.02,y,n,transform=a.get_yaxis_transform(),ha='right',va='center',weight='bold')
  else:
    a.plot(d[1:3],[y,y],color='k',lw=1.1);a.plot(d[0],y,'ko',ms=4.2)
    if d[3] is not None: a.plot(d[3],y,marker='D',mfc='w',mec='k',ms=4.8,ls='',zorder=1.5 if abs(d[3]-d[0])>.8 else 3,alpha=1)
    t.append(y);l.append(n)
  y+=1
a.axvline(0,color='k',lw=.8,ls='--');a.set_yticks(t,l);a.invert_yaxis();a.set_ylim(y-.4,-.6);a.set_xlabel('Gap, price minus payoff (percentage points)');a.tick_params(axis='y',length=0);a.set_xlim(-5,10)
for s in('top','right'): a.spines[s].set_visible(False)
f.tight_layout(pad=.3);f.savefig('figures/paper/figure1_nba_estimates.png',dpi=300)
