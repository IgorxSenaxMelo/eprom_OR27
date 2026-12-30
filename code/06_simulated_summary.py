import os, sys; HERE = os.path.dirname(os.path.abspath(__file__)); RES = os.path.join(HERE, '..', 'results')
import numpy as np; np.set_printoptions(legacy='1.25')
import pandas as pd,numpy as np
d=pd.read_csv(os.path.join(RES,'simulated_problems.csv')); m=d[d.K==6].copy(); med=m.gap.median(); print('N',len(m),'median gap',round(med,3)); m['close']=m.gap<med
c=[f'{p}_{g}{l}' for p in 'dcs' for g in 'wrb' for l in 'HML']
def t(g): return pd.Series({x:100*g[x].mean() for x in c})
def show(l,g):
    x=t(g); print(f'\n{l} n={len(g)}'); 
    for p,nm in(('d','E-PROM winner changes'),('c','most freq sampled winner changes'),('s','crisp winner stays 1st in runs')):
        print(' ',nm,{g_:[round(x[f'{p}_{g_}{L}'],1) for L in 'HML'] for g_ in 'wrb'})
show('ALL',m)
for a in(True,False): show('close' if a else 'clear',m[m.close==a])
for k in('dis','E','n'):
    for v in m[k].unique(): show(f'{k}={v}',m[m[k]==v])
k3=d[(d.E==3)&(d.n==8)]
for K in(4,6,10): show(f'K={K}',k3[k3.K==K])
m['more']=(m.s_rM<m.s_wM); print('\nratings reduce share more than weights in',round(100*m.more.mean(),1),'%; equal',round(100*(m.s_rM==m.s_wM).mean(),1))
p=m.d_bM.mean(); print('CI d_bM',round(196*np.sqrt(p*(1-p)/len(m)),1))
