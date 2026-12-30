import os, sys; HERE = os.path.dirname(os.path.abspath(__file__)); RES = os.path.join(HERE, '..', 'results')
import numpy as np; np.set_printoptions(legacy='1.25')
from unc import *
from case_data import E,w,a,IDS,m
types,dirs,pf,q,p,_=a; Rs=[E['DM1'],E['DM2']]; Vs=[np.asarray(v,float) for v in w['reference_rows']]
F=(0,.5,1,1.5); N={0:'crisp',.5:'High',1:'Medium',1.5:'Low'}
print('DETERMINISTIC first, lead, width of Rome-support')
for sw in F:
    print(N[sw],[ (lambda z:(IDS[int(np.argmax(z[0]))],round(float(np.sort(z[0])[-1]-np.sort(z[0])[-2]),3),[IDS[i] for i in np.argsort(-z[0])[:4]],round(float(z[1][3,3]-z[1][3,0]),2)))(eprom(Rs,Vs,types,dirs,pf,q,p,sw,sr)) for sr in F])
rng=np.random.default_rng(1)
print('SAMPLING share first'); 
for l,g in(('weights only',[(s,0) for s in F[1:]]),('ratings only',[(0,s) for s in F[1:]]),('both',[(s,s) for s in F[1:]])):
    for sw,sr in g:
        s=100*share(sample(rng,Rs,Vs,types,dirs,pf,q,p,sw,sr,10000)); print(l,N[max(sw,sr)],{IDS[i]:round(s[i],1) for i in np.argsort(-s) if s[i]>=.1})
print('per DM both'); 
for e in(0,1):
    for l,sw,sr in(('crisp',0,0),('w M',1,0),('r M',0,1),('both M',1,1),('both L',1.5,1.5)):
        s=100*share(sample(rng,Rs[e:e+1],Vs[e:e+1],types,dirs,pf,q,p,sw,sr,5000)); print('DM',e+1,l,{IDS[i]:round(s[i],1) for i in np.argsort(-s) if s[i]>=.5})
print('wide'); 
for s in(2,3):
    z=eprom(Rs,Vs,types,dirs,pf,q,p,s,s)[0]; print(s,[IDS[i] for i in np.argsort(-z)[:4]],z.round(3)[[3,1]])
