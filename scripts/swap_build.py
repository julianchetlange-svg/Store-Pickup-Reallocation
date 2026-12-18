"""Store pickup swap plan: low-usage stores trade their low-mileage pickups with high-usage locations (CAPEX deferral 2027)."""
import pandas as pd, zipcodes, numpy as np, json
from math import radians, sin, cos, asin, sqrt
from scipy.optimize import linear_sum_assignment
U='/mnt/user-data/uploads/'
d=json.load(open('data.json')); NM=len(d['months']); A={a['id']:a for a in d['assets']}
AD=pd.read_excel(U+'ed9ce39d-Address_List.xlsx'); AD=AD[AD['Store Number'].notna()]
AD['s']=AD['Store Number'].astype(str).str.replace('.0','',regex=False).str.lstrip('0')
Z={r.s:(r.Name, r.City, str(int(r['Postal Code'])).zfill(5)) for _,r in AD.iterrows()}
def ll(z): m=zipcodes.matching(z)[0]; return float(m['lat']), float(m['long'])
def hav(a,b):
    la1,lo1=map(radians,a); la2,lo2=map(radians,b); x=sin((la2-la1)/2)**2+cos(la1)*cos(la2)*sin((lo2-lo1)/2)**2; return 3958.8*2*asin(sqrt(x))
GPS={'601039':23499,'601036':15094,'601025':19828,'601037':9231,'601008':16519,'601048':17395,'600001':16476,'601031':20177,'601030':5330,'600008':30795,'600005':39155,
     '601009':24665,'601026':16154,'599007':202236,'599003':148529,'598008':147504,'596007':137636,'599030':119212,'600006':148990,'596002':137888,'599025':137002,
     '597002':132429,'599019':195427,'599004':167755,'600013':189155,'600014':140650,'599002':173967,'599031':145703,'599013':147932,'599029':88703}   # 599031, 599013, 599029: fuel-card odometers Nov 2026 (GPS pending)
EST={'599031','599013','599029'}
ann=lambda u: sum(A[u]['mi'])/NM*12
# low-usage stores (truck out)
donors=[('34','600008'),('84','601030'),('35','600005'),('101','601039'),('96','601036'),('97','601037'),('13','600001'),('57','601025'),('88','601048'),('85','601031'),('41','601026'),('3','601009'),('20','601008')]
# receiving locations (truck out); regional trucks based where they fuel (Sep–Nov fuel card cities)
# 12/18/26: 599007 is covered by Pharr CD spare 599029 and retired; 599031 (Pharr CD) and 599013 (Region 2, fuels in Gainesville) added
recv=[('450','599019','450'),('450','599004','450'),('52','599003','52'),('63','598008','63'),('8','596007','8'),('67','600006','67'),
      ('18','596002','18'),('53','599025','53'),('70','597002','70'),('761','600014','32'),('766','600013','35'),('355CD','599031','355')]
# receivers = the 12 pickups in the 2027 budget plan (12/18/26); 599013 is not budgeted
BUDGET={'599003','599004','599019','600006','600013','598008','599031','600014','596002','596007','599025','597002'}
assert {u for _,u,_ in recv}==BUDGET
NAME={'450':'Millworks','761':'Region 1','762':'Region 2','766':'Region 6','355CD':'Pharr Central Delivery'}
nm=lambda s: NAME[s] if s in NAME else Z[s][0]
Dm=np.array([[hav(ll(Z[a][2]),ll(Z[b][2])) for (_,_,b) in recv] for (a,_) in donors])
od=np.array([GPS[u] for _,u in donors]); ud=np.array([ann(u) for _,u in donors])
orr=np.array([GPS[u] for _,u,_ in recv]); ur=np.array([ann(u) for _,u,_ in recv])
# mileage fit: low-odometer trucks to high-usage locations AND high-odometer trucks to low-usage stores (2027 miles added to each truck)
Mm=np.outer(od, ur) + np.outer(ud, orr)[:, :] if False else (od[:,None]*ur[None,:] + ud[:,None]*orr[None,:])
def solve(wd, wm):
    C=wd*Dm/Dm.mean()+wm*Mm/Mm.mean(); r,c=linear_sum_assignment(C); return list(zip(r,c))
def stats(p):
    dist=sum(Dm[i,j] for i,j in p)
    hi=[od[i]+ur[j] for i,j in p]   # low-mileage truck at its new busy home, end of 2027
    lo=[orr[j]+ud[i] for i,j in p]  # high-mileage truck at its new quiet home, end of 2027
    return dict(dist=dist, miles_on_high=sum(ud[i] for i,j in p), mm=sum(Mm[i,j] for i,j in p), max_hi_odo=max(lo))
opts={k:solve(*w) for k,w in {'distance':(1,0),'mileage':(0,1),'balanced':(1,1)}.items()}
for k,p in opts.items(): print(k, {a:round(b) for a,b in stats(p).items()})
P=opts['balanced']
rows=[]
for i,j in P:
    ds,du=donors[i]; rs,ru,rb=recv[j]
    rows.append(dict(ds=ds,dname=nm(ds),dcity=Z[ds][1],dunit=du,dodo=GPS[du],dann=ud[i],rs=rs,rname=nm(rs),rbase=Z[rb][1],runit=ru,rodo=GPS[ru],rann=ur[j],dist=Dm[i,j],
                     dtype=A[du]['t'],rtype=A[ru]['t'],dorig=A[du]['o'],rorig=A[ru]['o'],odo_est=ru in EST))
    print(f"{ds:>4} {nm(ds):<15} {du} ({GPS[du]:>6}, {ud[i]:>6.0f}/yr) <-> {ru} ({GPS[ru]:>6}) {nm(rs):<12} base {Z[rb][1]:<12} {ur[j]:>6.0f}/yr  {Dm[i,j]:5.0f} mi")
paired={donors[i][1] for i,_ in P}
unpaired=[dict(store=ds,name=nm(ds),unit=du,odo=GPS[du],ann=ann(du)) for ds,du in donors if du not in paired]
print('unpaired', unpaired)
alt={k:dict(dist=float(stats(p)['dist']), pairs=[[donors[i][1],recv[j][1]] for i,j in p]) for k,p in opts.items()}
json.dump(dict(rows=rows, alt=alt, new_truck=55000, rates=d['rates'], bdays=307, built=pd.Timestamp.today().strftime('%Y-%m-%d'),
               unpaired=unpaired, extra=[dict(unit='599029',odo=GPS['599029'],odo_est=True,frm='Pharr Central Delivery (Pharr)',to='450 Millworks (New Braunfels)',dist=hav(ll(Z['355'][2]),ll(Z['450'][2])),yr=ann('599007'),covers='599007',dir='Spare → covers 599007'),
                     dict(unit='599007',odo=GPS['599007'],odo_est=False,frm='450 Millworks (New Braunfels)',to='Retire / sell',dist=0,yr=0,dir='Retire')]), open('swap.json','w'))
