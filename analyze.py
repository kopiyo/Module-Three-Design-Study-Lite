import pandas as pd, numpy as np, json, sys
d=pd.read_csv(sys.argv[1])
P='Low Access Numbers.'
bands=['1/2 Mile','1 Mile','10 Miles','20 Miles']
groups={'People':'all','Low Income People':'li','Children':'kids','Seniors':'sen'}
def metrics(df):
    out=pd.DataFrame(index=df.index)
    for b in bands:
        k=b.split()[0].replace('1/2','half')
        for g,s in groups.items():
            out[f'{s}_{k}']=df[f'{P}{g}.{b}']/df.Population*100
        out[f'veh_{k}']=df[f'Vehicle Access.{b}']/df['Housing Data.Total Housing Units']*100
        out[f'licomp_{k}']=np.where(df[f'{P}People.{b}']>0, df[f'{P}Low Income People.{b}']/df[f'{P}People.{b}'].replace(0,np.nan)*100, np.nan)
    return out
c=pd.concat([d[['County','State','Population']],metrics(d)],axis=1)
num=d.drop(columns=['County']).groupby('State').sum(numeric_only=True)
s=pd.concat([num[['Population']],metrics(num)],axis=1)
print('rows',len(d),'states',d.State.nunique(),'pop',d.Population.sum())
print(s.sort_values('li_1',ascending=False)[['all_1','li_1','kids_1','sen_1','veh_1','all_10','li_10','licomp_1']].round(1).to_string())
US=metrics(num.sum().to_frame().T)
print('US',US.round(2).T.to_string())
c.to_csv('county_metrics.csv',index=False); s.to_csv('state_metrics.csv')
# correlations county level
print(c[['all_1','li_1','veh_1','all_10','licomp_1']].corr(method='spearman').round(2))
print(c.describe().T[['mean','50%','max']].round(1).to_string())
# top counties
for col in ['li_1','veh_1','all_20']:
    print(col); print(c[c.Population>=10000].nlargest(8,col)[['County','State','Population',col]].round(1).to_string())
print('top LI counts'); x=d.nlargest(10,P+'Low Income People.1 Mile')[['County','State',P+'Low Income People.1 Mile']]; print(x.to_string())
