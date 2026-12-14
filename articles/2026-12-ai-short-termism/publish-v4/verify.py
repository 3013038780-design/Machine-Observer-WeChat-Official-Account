"""Independent bottom-up check using explicit posteriors for both signals."""
import csv
from itertools import product
from pathlib import Path

def audit(p,r,m,t,n,h,pen):
    states=list(product(range(3),range(3),range(4),(1,4)))
    v=dict.fromkeys(states,0.)
    for w in range(1,h+1):
        table={}
        for a,k,s,d in states:
            q=.25 if d==1 else .65
            def costs(prob,fee):
                res=[]
                for j in range(k,3):
                    next_s=min(s+(j!=0),3)
                    raw=fee+5*(j-k)+d*(.5+(a==j==0)+(a<2 and j<2)-m*s/3)
                    result=raw+max(0,raw-8)*pen
                    for b,weight in [(a,1-prob),(min(2,a+1),prob)]:
                        result+=weight*((1-q)*v[b,j,next_s,1]+q*v[b,j,next_s,4])
                    res.append(result)
                return res
            actions=costs(p,0)
            if a<2 and w>1:
                y=r*p+(1-r)*(1-p)
                actions.append(y*min(costs(r*p/y,t))+(1-y)*min(costs((1-r)*p/(1-y),t)))
            table[a,k,s,d]=min(actions)
            if (a,k,s,d)==(0,0,0,n): start=actions
        v=table
    return start
rows=list(csv.reader(Path(__file__).with_name('scenarios.csv').open()))[1:]
assert len(rows)==480
for row in rows:
    p,r,m,t,n,h,pen=map(float,row[:7])
    res=audit(p,r,m,t,int(n),int(h),pen)
    assert all(abs(x-float(y))<.0000051 for x,y in zip(res,row[7:11])),row
print('480 x 4 values verified')
