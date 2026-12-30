import os, sys; HERE = os.path.dirname(os.path.abspath(__file__)); RES = os.path.join(HERE, '..', 'results')
import numpy as np; np.set_printoptions(legacy='1.25')
from unc import *; from sim import problem; from multiprocessing import Pool; import pandas as pd
def job(a):
    seed,E_,n,K,dis=a; rng=np.random.default_rng(seed); s={'low':.5,'medium':1.,'high':2.}[dis]
    R,V=problem(rng,E_,n,K,s,s); Rs=[x.astype(float) for x in R]; Vs=list(V)
    ar=(['Ordinal']*K,[1]*K,[4]*K,[.5]*K,[1.5]*K); z0=eprom(Rs,Vs,*ar,0,0)[0]; i=int(np.argmax(z0)); o=dict(E=E_,n=n,K=K,dis=dis,seed=seed,gap=np.sort(z0)[-1]-np.sort(z0)[-2])
    for l,c in(('H',.5),('M',1),('L',1.5)):
        for g,sw,sr in(('w',c,0),('r',0,c),('b',c,c)):
            z=eprom(Rs,Vs,*ar,sw,sr)[0]; o[f'd_{g}{l}']=int(np.argmax(z)!=i)
            sh=share(sample(rng,Rs,Vs,*ar,sw,sr,400)); o[f's_{g}{l}']=sh[i]; o[f'c_{g}{l}']=int(np.argmax(sh)!=i)
    return o
if __name__=='__main__':
    jobs=[];s=900000
    for E_ in(2,3,5,8):
        for n in(4,8,12):
            for d in('low','medium','high'):
                for _ in range(100): jobs.append((s,E_,n,6,d)); s+=1
    for K in(4,10):
        for d in('low','medium','high'):
            for _ in range(150): jobs.append((s,3,8,K,d)); s+=1
    import random; random.Random(0).shuffle(jobs)
    with Pool() as p: out=p.map(job,jobs,chunksize=10)
    pd.DataFrame(out).to_csv(os.path.join(RES,'simulated_problems.csv'),index=False); print(len(out))
