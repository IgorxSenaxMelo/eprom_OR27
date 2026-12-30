"""Loads the honeymoon case: evaluations, FAHP-Express comparisons and criteria configuration."""
import os, json
import numpy as np
from core.data_loader import *; from core.validation import *
from core.e_prom_core import run_e_prom, build_fuzzy_matrix; from core.monte_carlo import run_e_prom_monte_carlo as mc
from core.analysis import *; from core.thresholds import PREF_CODES
from core.promethee import promethee_i_relation as rel, pref_array, run_fuzzy_promethee_trap as R
from core.fuzzy_numbers import defuzz_coa
np.set_printoptions(linewidth=220,suppress=True)
D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','data'); ev=os.path.join(D,'evaluations.xlsx'); fa=os.path.join(D,'fahp_express.xlsx')
d=read_expert_workbook(ev); w=read_fahp_workbook(fa,d["criteria"],d["expert_names"])
c=json.load(open(os.path.join(D,'configuration.json')))["criteria"]; c={x["name"].lower():x for x in c}; c=[c[n.lower()] for n in d["criteria"]]
a=([x["type"] for x in c],[1 if x["direction"]=="Maximize" else -1 for x in c],[PREF_CODES[x["preference"]] for x in c],[x["q"] for x in c],[x["p"] for x in c],[x["scale"] or 0 for x in c])
P=w["precision_levels"]; W=w["w_fuzzy_individual"]; E=d["evaluations"]; IDS=d["ids"]; m=len(IDS); CR=d["criteria"]
def order(ph): return [IDS[i] for i in np.argsort(-ph)]
def sub(E,ix=None,ch={}):
    out={}
    for n in E:
        X=np.array(np.asarray(E[n],float))
        for (i,k),dv in ch.items(): X[i,k]+=dv
        out[n]=X if ix is None else X[ix]
    return out
E={n:np.array(np.asarray(E[n],float)) for n in E}
