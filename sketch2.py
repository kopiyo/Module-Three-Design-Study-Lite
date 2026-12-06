import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt, numpy as np
from matplotlib.patches import Rectangle, FancyArrowPatch
rng=np.random.default_rng(5)
with plt.xkcd(scale=1.2,length=120,randomness=2):
    fig=plt.figure(figsize=(12,5.6)); ax=fig.add_axes([0,0,1,1]); ax.set_xlim(0,120); ax.set_ylim(0,56); ax.axis('off')
    ax.text(3,52,'Version 2 additions (low fidelity sketch, no real data)',fontsize=16)
    ax.add_patch(Rectangle((3,40),48,6,fill=False)); ax.text(5,42,'Distance: [ 1/2 | 1 | 10 | 20 miles  v ]  -> all views',fontsize=10)
    ax.text(5,30,'Same views A, B, C as before.\nThe distance menu now changes all of them,\nso the urban (1 mile) and rural (10 mile)\nmeasures can be compared.',fontsize=11)
    ax.add_patch(Rectangle((60,3),57,44,fill=False,lw=2)); ax.text(62,43,'D. Top 10 counties by NUMBER of',fontsize=12); ax.text(62,40,'low income people far from a store',fontsize=12)
    v=np.sort(rng.uniform(5,40,10))[::-1]
    for i,x in enumerate(v):
        y=35-i*3.1; ax.add_patch(Rectangle((75,y),x,2.2,facecolor='0.15' if i==1 else 'C1')); ax.text(62,y+.3,'county '+str(i+1),fontsize=9)
    ax.text(76,4.5,'count label + (% of county)',fontsize=9)
    ax.add_patch(FancyArrowPatch((90,29),(40,14),arrowstyle='->',mutation_scale=20,lw=1.5,color='C0'))
    ax.text(18,9,'click a bar: circle that county\nin the scatterplot (view B)',fontsize=11,color='C0')
    fig.savefig('prototype_sketch_v2.png',dpi=130)
