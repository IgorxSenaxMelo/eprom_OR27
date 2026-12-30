import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
plt.rcParams.update({"font.family":"serif","font.serif":["STIXGeneral"],"mathtext.fontset":"stix","font.size":9,"pdf.fonttype":42})
x=[0,1,2,3]; L=["None","High","Medium","Low"]
P=[("(a) Case: Rome",[100,100,100,100],[100,99.1,82.8,65.2],[100,98.9,82.4,63.6]),("(b) 3,600 simulated problems",[100,98.2,96.2,95.0],[100,94.9,88.2,82.9],[100,94.5,87.6,82.2])]
f,ax=plt.subplots(1,2,figsize=(4.8,2.0),sharey=True,gridspec_kw={'width_ratios':[1.25,1]})
for a,(t,w,r,b) in zip(ax,P):
    a.plot(x,w,"-o",color="black",mfc="white",ms=5,lw=1.1,label="Weights only"); a.plot(x,r,"--s",color="0.45",ms=4.5,lw=1.1,label="Ratings only"); a.plot(x,b,":^",color="black",ms=4.5,lw=1.3,label="Both")
    if a is ax[0]:
        a.plot([4],[100],"o",color="black",mfc="white",ms=5); a.plot([4],[97.0],"s",color="0.45",ms=4.5); a.plot([4],[95.7],"^",color="black",ms=4.5)
        a.axvline(3.5,color="0.7",lw=.6); a.annotate("96%",(4,95.7),xytext=(0,-11),textcoords="offset points",ha="center",fontsize=8); a.set_xlim(-.2,4.5)
    a.set_title(t,fontsize=9); a.set_xticks(x+[4] if a is ax[0] else x,L+["Stated"] if a is ax[0] else L); a.set_ylim(55,104); a.set_yticks([60,70,80,90,100]); a.grid(axis="y",color="0.88",lw=.5); a.set_axisbelow(True)
    for s in("top","right"): a.spines[s].set_visible(False)
    a.set_xlabel("Certainty",fontsize=9)
ax[0].set_ylabel("First place kept (%)"); ax[0].legend(frameon=False,fontsize=8,loc="lower left",handlelength=2.4)
f.tight_layout(pad=.3,w_pad=1); f.savefig("../results/figure2.pdf")
