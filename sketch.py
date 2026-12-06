import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt, numpy as np
from matplotlib.patches import Rectangle, FancyArrowPatch
rng=np.random.default_rng(3)
with plt.xkcd(scale=1.2,length=120,randomness=2):
    fig=plt.figure(figsize=(13,8.2))
    ax=fig.add_axes([0,0,1,1]); ax.set_xlim(0,130); ax.set_ylim(0,82); ax.axis('off')
    ax.text(3,78,'Food Access Explorer  (low fidelity sketch, no real data)',fontsize=17)
    ax.add_patch(Rectangle((3,70),40,5,fill=False)); ax.text(4.5,71.5,'Measure:  [ % low income & far from store  v ]',fontsize=10)
    # tile map
    ax.add_patch(Rectangle((3,26),60,42,fill=False,lw=2)); ax.text(5,64.5,'A. State tile map (1 square = 1 state)',fontsize=12)
    cols=[0.15,0.35,0.55,0.8]
    for r in range(6):
        for k in range(11):
            if rng.random()<0.7:
                g=rng.choice(cols); ax.add_patch(Rectangle((6+k*5.1,56-r*4.6),4.4,4,facecolor=str(1-g),edgecolor='k'))
    ax.add_patch(Rectangle((6+6*5.1,56-4*4.6),4.4,4,facecolor="0.2",lw=4,edgecolor="C3"))
    ax.text(5,27.5,'light = good access   dark = poor access     click a state to select it',fontsize=9)
    # bars
    ax.add_patch(Rectangle((3,2),60,22,fill=False,lw=2)); ax.text(5,20.5,'C. Who is far from a store? (selected state vs US)',fontsize=12)
    labs=['all','low inc.','children','seniors']
    for i,l in enumerate(labs):
        y=16-i*3.6; v=rng.uniform(8,30); u=v*rng.uniform(.5,.9)
        ax.add_patch(Rectangle((17,y),v,1.4,facecolor='C3')); ax.add_patch(Rectangle((17,y-1.5),u,1.4,facecolor='0.7'))
        ax.text(5,y-.6,l,fontsize=10)
    ax.text(45,4,'red = state, gray = US',fontsize=9)
    # scatter
    ax.add_patch(Rectangle((67,2),60,66,fill=False,lw=2)); ax.text(69,64.5,'B. Counties: distance vs no car',fontsize=12)
    ax.plot([73,73],[8,60],'k'); ax.plot([73,123],[8,8],'k')
    ax.text(85,4,'% people far from a store  ->',fontsize=10); ax.text(69,22,'% homes with no car  ->',fontsize=10,rotation=90)
    x=rng.uniform(76,120,70); y=8+ (x-73)*rng.uniform(0.05,0.6,70)
    ax.scatter(x,y,s=rng.uniform(10,120,70),c='0.75',edgecolor='0.5')
    xs=rng.uniform(95,120,12); ys=8+(xs-73)*rng.uniform(0.3,0.8,12)
    ax.scatter(xs,ys,s=rng.uniform(20,150,12),c='C3',edgecolor='k')
    ax.text(100,55,'top right = worst:\nfar AND no car',fontsize=10)
    ax.text(75,12,'dot size = population\nred = counties in selected state',fontsize=9)
    ax.add_patch(FancyArrowPatch((52,40),(90,45),arrowstyle='->',mutation_scale=20,lw=1.5,color='C0'))
    ax.text(55,46,'click links views',fontsize=10,color='C0')
    ax.add_patch(FancyArrowPatch((40,30),(35,22),arrowstyle='->',mutation_scale=20,lw=1.5,color='C0'))
    fig.savefig('prototype_sketch.png',dpi=130)
