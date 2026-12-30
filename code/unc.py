"""Separate uncertainty of weights (sw) and ratings (sr): 0 none, 0.5 high, 1 medium, 1.5 low certainty."""
import numpy as np
from core.fahp import fuzzy_comparison_matrix, calc_fahp_buckley
from core.promethee import pref_array, run_fuzzy_promethee_trap as FP
from core.fuzzy_numbers import defuzz_coa_array
from core.e_prom_core import TFN_EVAL_9
B9=np.asarray(TFN_EVAL_9,float)
def fw(v,s):
    if s==0:
        A=v[None,:]/v[:,None]; r=np.exp(np.log(A).mean(1)); return np.repeat((r/r.sum())[:,None],4,1)
    return calc_fahp_buckley(fuzzy_comparison_matrix(v,np.full(len(v),float(s))))[1]
def fr(X,types,s):
    out=np.repeat(X[:,:,None],4,2).astype(float)
    for k,t in enumerate(types):
        if t=='Ordinal':
            b=B9[X[:,k].astype(int)-1]; out[:,k]=np.sort(np.clip(X[:,k,None]+s*(b-X[:,k,None]),1,9),1)
        else: out[:,k]=X[:,k,None]*(1+s*np.array([-.10,-.04,.04,.10]))
    return out
def eprom(Rs,Vs,types,dirs,pf,q,p,sw,sr):
    pn=np.mean([FP(fr(R,types,sr),fw(V,sw),dirs,pf,q,p)[5] for R,V in zip(Rs,Vs)],0)
    return defuzz_coa_array(pn),pn
def trap(rng,T,size):
    """sample with density proportional to the trapezoidal membership"""
    a,b,c,d=[np.broadcast_to(T[...,i],size) for i in range(4)]; L=(b-a)/2; M=c-b; H=(d-c)/2; tot=L+M+H; u=rng.random(size)*np.where(tot>0,tot,1); z=rng.random(size)
    x=np.where(u<L,a+(b-a)*np.sqrt(z),np.where(u<L+M,b+(c-b)*z,d-(d-c)*np.sqrt(z))); return np.where(tot>0,x,a)
def cmpT(v,s):
    m=np.stack([fuzzy_comparison_matrix(np.array([1.,x]),np.full(2,float(s)))[0,1] for x in v]) if s>0 else np.repeat(v[:,None],4,1); return m
def sample(rng,Rs,Vs,types,dirs,pf,q,p,sw,sr,B=1000):
    """crisp PROMETHEE II on values drawn inside the stated fuzzy judgments"""
    n,K=Rs[0].shape; ph=np.zeros((B,n))
    for R,V in zip(Rs,Vs):
        v=trap(rng,cmpT(V,sw),(B,K)); w=(1/v)/(1/v).sum(1,keepdims=True)
        X=trap(rng,fr(R,types,sr),(B,n,K))
        for k in range(K):
            D=dirs[k]*(X[:,:,None,k]-X[:,None,:,k]); Pk=pref_array(D,pf[k],q[k],p[k]); ph+=w[:,k,None]*(Pk.sum(2)-Pk.sum(1))/(n-1)
    return ph/len(Rs)
def top(ph): return (ph>=ph.max(1,keepdims=True)-1e-12).astype(float)
def share(ph): t=top(ph); return (t/t.sum(1,keepdims=True)).mean(0)
