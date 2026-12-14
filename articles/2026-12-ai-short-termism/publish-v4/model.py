"""Finite-horizon decision experiment. All inputs are illustrative, in hours."""
from functools import lru_cache
from itertools import product
from pathlib import Path
import csv

def solve(p=.35,r=.9,m=.15,t=.05,h=12,n=1,c=5,pen=.5,cap=8):
    # a = automated steps, k = learned steps (up to two).
    # Tool automates in the same order as training. Practice in transferable
    # checks survives automation. s = completed weeks practising with training.
    assert 0<=p<=1 and .5<=r<=1 and 0<=m<=.5
    @lru_cache(None)
    def value(w,a,k,s,d):
        if w==0: return 0.
        return min(choices(w,a,k,s,d).values())
    def choices(w,a,k,s,d):
        q=p if a<2 and w>1 else 0.
        busy=.65 if d==4 else .25
        # Each option's cost for each next release outcome, conditional on current workload.
        def cost(j,z,test):
            work=d*(2.5-max(a,j)-m*s/3)
            hrs=work+c*(j-k)+test
            now=hrs+pen*max(0,hrs-cap)
            u=min(3,s+int(j>0))
            return now+sum(b*value(w-1,min(2,a+z),j,u,x) for x,b in [(1,1-busy),(4,busy)])
        def pairs(test):
            return [(cost(j,0,test),cost(j,1,test)) for j in range(k,3)]
        base=pairs(0)
        options={j+k:(1-q)*l+q*u for j,(l,u) in enumerate(base)}
        if 0<q<1 and r>.5:
            test=pairs(t)
            # Minimise conditional expected cost after seeing each signal.
            options['test']=sum(min((1-q)*f*l+q*g*u for l,u in test)
                                for f,g in [(1-r,r),(r,1-r)])
        return options
    opts=choices(h,0,0,0,n)
    return opts

if __name__=='__main__':
    out=Path(__file__).with_name('scenarios.csv')
    with out.open('w',newline='') as f:
        w=csv.writer(f)
        w.writerow(['weekly_p','signal_accuracy','transfer_hours','test_hours','jobs','weeks','extra_per_overtime_hour','wait','one','two','test','first','gap_hours'])
        for p,r,m,t,n,h,pen in product([.05,.2,.35,.55,.8],[.6,.9],[0,.15,.45],[.05,.25],[1,4],[6,12],[0,.5]):
            o=solve(p,r,m,t,h,n,pen=pen)
            rank=sorted(o,key=o.get)
            w.writerow([p,r,m,t,n,h,pen,*[round(o[i],5) for i in (0,1,2,'test')],rank[0],round(o[rank[1]]-o[rank[0]],5)])
    assert solve(h=1,pen=0)=={0:2.5,1:6.5,2:10.5}
    assert abs(solve(p=1,m=0,pen=0,h=2)[0]-5.125)<1e-8
    for p in [.05,.2,.35,.55,.8]:
        for n in [1,4]:
            o=solve(p=p,n=n,t=.05)
            print(p,n,{k:round(v,3) for k,v in o.items()})
