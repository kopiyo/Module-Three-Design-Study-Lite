import pandas as pd, json, sys, plotly, os
src, version, mode, out = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4]
d=pd.read_csv(src)
d['County']=d.County.str.replace('Do_\u00a1\u00bea','Do\u00f1a',regex=False)
P='Low Access Numbers.'
bands=['1/2 Mile','1 Mile','10 Miles','20 Miles']
G=[('all','People'),('li','Low Income People'),('kids','Children'),('sen','Seniors')]
rec={'n':d.County.tolist(),'s':d.State.tolist(),'pop':d.Population.tolist(),'hu':d['Housing Data.Total Housing Units'].tolist()}
for i,b in enumerate(bands):
    for k,g in G: rec[f'{k}{i}']=d[f'{P}{g}.{b}'].round().astype(int).tolist()
    rec[f'veh{i}']=d[f'Vehicle Access.{b}'].round().astype(int).tolist()
tiles={'AK':(0,0),'ME':(0,11),'WI':(1,6),'VT':(1,10),'NH':(1,11),'WA':(2,1),'ID':(2,2),'MT':(2,3),'ND':(2,4),'MN':(2,5),'IL':(2,6),'MI':(2,7),'NY':(2,9),'MA':(2,10),
'OR':(3,1),'NV':(3,2),'WY':(3,3),'SD':(3,4),'IA':(3,5),'IN':(3,6),'OH':(3,7),'PA':(3,8),'NJ':(3,9),'CT':(3,10),'RI':(3,11),
'CA':(4,1),'UT':(4,2),'CO':(4,3),'NE':(4,4),'MO':(4,5),'KY':(4,6),'WV':(4,7),'VA':(4,8),'MD':(4,9),'DE':(4,10),
'AZ':(5,2),'NM':(5,3),'KS':(5,4),'AR':(5,5),'TN':(5,6),'NC':(5,7),'SC':(5,8),'DC':(5,9),
'OK':(6,4),'LA':(6,5),'MS':(6,6),'AL':(6,7),'GA':(6,8),'HI':(7,0),'TX':(7,4),'FL':(7,9)}
ab={'Alabama':'AL','Alaska':'AK','Arizona':'AZ','Arkansas':'AR','California':'CA','Colorado':'CO','Connecticut':'CT','Delaware':'DE','District of Columbia':'DC','Florida':'FL','Georgia':'GA','Hawaii':'HI','Idaho':'ID','Illinois':'IL','Indiana':'IN','Iowa':'IA','Kansas':'KS','Kentucky':'KY','Louisiana':'LA','Maine':'ME','Maryland':'MD','Massachusetts':'MA','Michigan':'MI','Minnesota':'MN','Mississippi':'MS','Missouri':'MO','Montana':'MT','Nebraska':'NE','Nevada':'NV','New Hampshire':'NH','New Jersey':'NJ','New Mexico':'NM','New York':'NY','North Carolina':'NC','North Dakota':'ND','Ohio':'OH','Oklahoma':'OK','Oregon':'OR','Pennsylvania':'PA','Rhode Island':'RI','South Carolina':'SC','South Dakota':'SD','Tennessee':'TN','Texas':'TX','Utah':'UT','Vermont':'VT','Virginia':'VA','Washington':'WA','West Virginia':'WV','Wisconsin':'WI','Wyoming':'WY'}
assert set(ab)==set(d.State) and set(ab.values())==set(tiles), (set(ab.values())^set(tiles))
if mode=='inline':
    js=open(os.path.join(os.path.dirname(plotly.__file__),'package_data','plotly.min.js')).read()
    script=f'<script>{js}</script>'
else:
    script='<script src="https://cdn.jsdelivr.net/npm/plotly.js-dist-min@2.35.2/plotly.min.js"></script>'
html=open('template.html').read()
html=html.replace('/*DATA*/',f'const D={json.dumps(rec)};const TILES={json.dumps(tiles)};const AB={json.dumps(ab)};const VERSION={version};').replace('<!--PLOTLY-->',script)
open(out,'w').write(html)
print('ok',len(html))
