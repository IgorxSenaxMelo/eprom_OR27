import os, sys; HERE = os.path.dirname(os.path.abspath(__file__)); RES = os.path.join(HERE, '..', 'results')
import numpy as np; np.set_printoptions(legacy='1.25')
from unc import *
from case_data import E,w,a,IDS,CR
types,dirs,pf,q,p,_=a; Rs=[E['DM1'],E['DM2']]; Vs=[np.asarray(v,float) for v in w['reference_rows']]; rng=np.random.default_rng(3)
# which criterion's rating precision matters most: only criterion k imprecise (Medium) / all but k
import unc
base=unc.fr
for k,c in enumerate(CR):
    def f(R,t,s,k=k): 
        o=np.repeat(R[:,:,None],4,2).astype(float); o[:,k]=base(R,t,s)[:,k]; return o
    unc.fr=f; s=100*share(sample(rng,Rs,Vs,types,dirs,pf,q,p,0,1.5,8000)); print('only',c,round(s[3],1),IDS[int(np.argsort(-s)[1])],round(np.sort(s)[-2],1))
unc.fr=base
