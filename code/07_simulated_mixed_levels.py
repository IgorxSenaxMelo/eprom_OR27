import os, sys; HERE = os.path.dirname(os.path.abspath(__file__)); RES = os.path.join(HERE, '..', 'results')
import numpy as np; np.set_printoptions(legacy='1.25')
from unc import *; from sim import problem; from multiprocessing import Pool; import pandas as pd
import unc
def cv(V,sv): return np.stack([fuzzy_comparison_matrix(np.array([1.,x]),np.full(2,s))[0,1] if s>0 else np.full(4,x) for x,s in zip(V,sv)])
def smp(rng,Rs,Vs,CW,S,B):
    n,K=Rs[0].shape; ph=np.zeros((B,n))
    for e in range(len(Rs)):
        v=trap(rng,cv(Vs[e],CW[e]),(B,K)); wt=(1/v)/(1/v).sum(1,keepdims=True)
        T=np.stack([fr(Rs[e][:,[k]],['Ordinal'],S[e,k])[:,0] for k in range(K)],1); X=trap(rng,T,(B,n,K))
        for k in range(K):
            D=X[:,:,None,k]-X[:,None,:,k]; Pk=pref_array(D,4,.5,1.5); ph+=wt[:,k,None]*(Pk.sum(2)-Pk.sum(1))/(n-1)
    return share(ph/len(Rs))
def job(a):
    seed,E_,n,K,dis=a; rng=np.random.default_rng(seed); s={'low':.5,'medium':1.,'high':2.}[dis]
    R,V=problem(rng,E_,n,K,s,s); Rs=[x.astype(float) for x in R]; Vs=list(V)
    z0=eprom(Rs,Vs,['Ordinal']*K,[1]*K,[4]*K,[.5]*K,[1.5]*K,0,0)[0]; i=int(np.argmax(z0)); g=np.sort(z0)
    o=dict(E=E_,n=n,dis=dis,seed=seed,gap=g[-1]-g[-2]); Z=np.zeros((E_,K)); r2=np.random.default_rng(seed+10**7)
    c=r2.choice([.5,1,1.5],(E_,K)); q=r2.choice([.5,1,1.5],(E_,K)); M=Z+1
    for l,A,B in(('w',c,Z),('r',Z,q),('b',c,q),('chk_r',Z,M),('chk_w',M,Z)): o[l]=smp(r2,Rs,Vs,A,B,400)[i]
    return o
if __name__=='__main__':
    g=pd.read_csv(os.path.join(RES,'simulated_problems.csv')); g=g[g.K==6]
    with Pool() as p: d=pd.DataFrame(p.map(job,[tuple(x) for x in g[['seed','E','n','K','dis']].itertuples(index=False)],chunksize=10))
    d.to_csv(os.path.join(RES,'simulated_mixed_levels.csv'),index=False); c=['w','r','b','chk_w','chk_r']; m=g.merge(d,on='seed',suffixes=('','_y'))
    print(len(d),abs(m.gap-m.gap_y).max()); print((100*d[c].mean()).round(1).to_dict(),'uniform M',(100*g[['s_wM','s_rM','s_bM']].mean()).round(1).to_dict())
    print('close',(100*d[d.gap<d.gap.median()][c].mean()).round(1).to_dict()); 
    for k in('E','n','dis'): print((100*d.groupby(k)[['w','r','b']].mean()).round(1))
