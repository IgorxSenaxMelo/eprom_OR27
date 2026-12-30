import os, sys; HERE = os.path.dirname(os.path.abspath(__file__)); RES = os.path.join(HERE, '..', 'results')
import numpy as np; np.set_printoptions(legacy='1.25')
from unc import *; from sim import problem; from multiprocessing import Pool; import pandas as pd
V={'base level .5/1.5':(4,.5,1.5),'level 1/3':(4,1,3),'usual':(1,0,0),'linear 0/3':(3,0,3),'linear 1/4':(5,1,4)}
def job(a):
    name,seed=a; pf,q,p=V[name]; rng=np.random.default_rng(seed); K=6; R,U=problem(rng,3,8,K,1.,1.); Rs=[x.astype(float) for x in R]; Vs=list(U)
    ar=(['Ordinal']*K,[1]*K,[pf]*K,[q]*K,[p]*K); i=int(np.argmax(eprom(Rs,Vs,*ar,0,0)[0])); o=dict(v=name)
    for l,sw,sr in(('w M',1,0),('w L',1.5,0),('w x3',3,0),('r H',0,.5),('r M',0,1),('r L',0,1.5),('b M',1,1)):
        o['s '+l]=100*share(sample(rng,Rs,Vs,*ar,sw,sr,400))[i]; o['d '+l]=100*int(np.argmax(eprom(Rs,Vs,*ar,sw,sr)[0])!=i)
    return o
if __name__=='__main__':
    from core.thresholds import PREF_CODES; print(PREF_CODES)
    with Pool() as p: out=p.map(job,[(n,700000+s) for n in V for s in range(400)],chunksize=10)
    print(pd.DataFrame(out).groupby('v').mean().round(1).to_string())
