import os, sys; HERE = os.path.dirname(os.path.abspath(__file__)); RES = os.path.join(HERE, '..', 'results')
import numpy as np; np.set_printoptions(legacy='1.25')
from case_data import *
r=run_e_prom(E,W,*a,precision_levels=P); C=np.asarray(criterion_contributions(flow_terms(E,W,*a,precision_levels=P)))
if C.shape[0]!=m: C=C.T
print(C.shape, IDS, abs(C.sum(1)-r["phi_net"]).max()); ix={c:i for i,c in enumerate(CR)}
G=[("Memorable experiences","Scenery"),("Comfort and logistics","Climate"),("COST",),("Gastronomy","Rest"),("Romance",)]
O=np.stack([C[:,[ix[c] for c in g]].sum(1) for g in G],1)
def ind(e):
    n=['DM1','DM2'][e]; p=run_e_prom({n:E[n]},W[:,:,[e]],*a,precision_levels=[P[e]])["phi_net"]; return (-p).argsort().argsort()+1
R=[ind(0),ind(1)]; None
f=lambda x: (lambda s:s if s[0]!='-' else '$'+s+'$')(f'{x:.3f}')
for i in np.argsort(-r["phi_net"]): print(IDS[i],'&',f(r["phi_net"][i]),'&',R[0][i],'&',R[1][i],'&',' & '.join(f(x) for x in O[i]),r'\\')
