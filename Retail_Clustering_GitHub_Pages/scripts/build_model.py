"""Rebuild browser deployment from the Group 7 C7-C12 preparation export.
Usage: python scripts/build_model.py /path/to/05_Data_Preparation_C7_C12_Output.zip
"""
import sys, json, zipfile
from pathlib import Path
import numpy as np
import pandas as pd
import sklearn
from sklearn.cluster import KMeans
from sklearn.preprocessing import RobustScaler
from sklearn.metrics import silhouette_score
from threadpoolctl import threadpool_limits
root=Path(__file__).resolve().parents[1]; out=root/'data'; out.mkdir(exist_ok=True)
with zipfile.ZipFile(sys.argv[1]) as z:
    raw=pd.read_csv(z.open('clustering/01_Raw_Features.csv'),dtype={'Place_FIPS':str})
    master=pd.read_csv(z.open('master/01_Master_Dataset.csv'),dtype={'Place_FIPS':str},low_memory=False)
    params=json.load(z.open('00_Preprocessing_Parameters.json'))
features=params['cluster_features']; logs=params['cluster_log1p']; n=len(raw)
assert n==7173 and raw.Place_FIPS.is_unique and raw.Year.eq(2025).all()
x=raw[features].astype(float).copy(); x[logs]=np.log1p(x[logs]); scaler=RobustScaler(); scaled=scaler.fit_transform(x)
assert np.allclose(scaler.center_,params['cluster_scaler_center']) and np.allclose(scaler.scale_,params['cluster_scaler_scale'])
weights=np.array([.5/5]*5+[.5/3]*3); X=scaled*np.sqrt(weights)
with threadpool_limits(limits=2): m=KMeans(n_clusters=3,n_init=20,random_state=42).fit(X)
raw['Cluster']=m.labels_; pct=raw[features].rank(pct=True,method='average')*100
raw['Risk_Score']=pct[features[:5]].mean(axis=1); raw['Opportunity_Score']=pct[features[5:]].mean(axis=1)
raw=raw.merge(master.loc[master.Year.eq(2025),['Place_FIPS','Selected_Crime_Rate','Income_High_MOE_Review']],on='Place_FIPS',how='left',validate='one_to_one')
counts=raw.Cluster.value_counts().sort_index().tolist(); assert counts==[332,1477,5364],counts
idx=np.sort(np.random.default_rng(42).choice(n,1500,replace=False)); sil=float(silhouette_score(X[idx],m.labels_[idx])); assert round(sil,4)==.3708,sil
assert np.array_equal(m.predict(X),m.labels_)
assert np.allclose(raw.loc[:4,'Risk_Score'],[67.070961,80.995399,41.296529,67.427854,89.845253],atol=1e-5)
names=['Priority Expansion','Selective Expansion','Strategic Expansion']; clusters=[]
for k,t in raw.groupby('Cluster'):
    clusters.append({'id':int(k),'count':len(t),'risk':float(t.Risk_Score.median()),'opportunity':float(t.Opportunity_Score.median()),'recommendation':names[k],'medians':{f:float(v) for f,v in t[features].median().items()},'selected_rate':float(t.Selected_Crime_Rate.median())})
assert np.allclose([c['risk'] for c in clusters],[46.69,20.15,56.98],atol=.005)
assert np.allclose([c['opportunity'] for c in clusters],[76.24,36.68,52.76],atol=.005)
model={'name':'K-Means Balanced','year':2025,'features':features,'log_features':logs,'center':scaler.center_.tolist(),'scale':scaler.scale_.tolist(),'weights':weights.tolist(),'centroids':m.cluster_centers_.tolist(),'risk_cut':float(raw.Risk_Score.median()),'opportunity_cut':float(raw.Opportunity_Score.median()),'metrics':{'Silhouette':sil,'Coverage':1.0,'Min_Share':min(counts)/n},'clusters':clusters,'sklearn_version':sklearn.__version__,'seed':42,'n_init':20,'reference_count':n,'comparison':[{'name':'K-Means balanced','k':3,'coverage':1,'silhouette':.3708,'min_share':.0463},{'name':'K-Means equal','k':3,'coverage':1,'silhouette':.373,'min_share':.0454},{'name':'Ward','k':2,'coverage':1,'silhouette':.28,'min_share':.2928},{'name':'DBSCAN','k':4,'coverage':.9615,'silhouette':.4131,'min_share':.0029}]}
cols=['Place_FIPS','State','City','Cluster','Risk_Score','Opportunity_Score','Selected_Crime_Rate','Small_Population_Flag','Income_High_MOE_Review']+features
raw[cols].to_csv(out/'cities.csv',index=False)
(out/'cities.json').write_text(raw[cols].to_json(orient='records',double_precision=15),encoding='utf-8')
(out/'model.json').write_text(json.dumps(model,indent=2,allow_nan=False),encoding='utf-8')
print('Reproduced:',counts,'silhouette',sil,'thresholds',model['risk_cut'],model['opportunity_cut'])
