import os, sys; HERE = os.path.dirname(os.path.abspath(__file__)); RES = os.path.join(HERE, '..', 'results')
import numpy as np; np.set_printoptions(legacy='1.25')
from unc import *
import unc
from case_data import E,w,a,IDS,CR,P
types,dirs,pf,q,p,_=a; Rs=[E['DM1'],E['DM2']]; Vs=[np.asarray(v,float) for v in w['reference_rows']]
L={'High':.5,'Medium':1.,'Low':1.5}
C=[k for k in w if 'conf' in k.lower()]
S=np.array([[L[x] for x in r] for r in P]); 
def tov(x): return np.array([[L.get(str(y),y) for y in r] for r in x],float)
CW=tov(w[C[0]]) if C else S
print('prec',S,'conf',CW)
fr0=unc.fr
def frv(R,sv):
    o=np.repeat(R[:,:,None],4,2).astype(float)
    for k in range(R.shape[1]): o[:,k]=fr0(R,types,sv[k])[:,k]
    return o
def cv(V,sv): return np.stack([fuzzy_comparison_matrix(np.array([1.,x]),np.full(2,s))[0,1] if s>0 else np.full(4,x) for x,s in zip(V,sv)])
def run(rng,CW,S,B=10000):
    n,K=Rs[0].shape; ph=np.zeros((B,n))
    for e in(0,1):
        v=trap(rng,cv(Vs[e],CW[e]),(B,K)); wt=(1/v)/(1/v).sum(1,keepdims=True); X=trap(rng,frv(Rs[e],S[e]),(B,n,K))
        for k in range(K):
            D=dirs[k]*(X[:,:,None,k]-X[:,None,:,k]); Pk=pref_array(D,pf[k],q[k],p[k]); ph+=wt[:,k,None]*(Pk.sum(2)-Pk.sum(1))/(n-1)/2
    return 100*share(ph)
rng=np.random.default_rng(5); Z=np.zeros_like(S)
for n,cw,s in(('CHECK all Medium',Z+1,Z+1),('w',CW,Z),('r',Z,S),('both',CW,S)):
    x=run(rng,cw,s); print(n,{IDS[i]:round(x[i],1) for i in np.argsort(-x) if x[i]>.1})
# random mixed levels per person and criterion
R=[[],[],[]]
for t in range(200):
    cw=rng.choice([.5,1,1.5],S.shape); s=rng.choice([.5,1,1.5],S.shape)
    for j,(c_,s_) in enumerate(((cw,Z),(Z,s),(cw,s))): R[j].append(run(rng,c_,s_,1000)[3])
for l,r in zip(('w','r','both'),R): print('mixed',l,np.mean(r).round(1),np.min(r).round(1),np.max(r).round(1))
