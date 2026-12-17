import numpy as np
from scipy.integrate import solve_ivp
from pathlib import Path
exec(Path('cathedral_autonomous.py').read_text().split('for dynamic in [False,True]:')[0])
m=np.tanh(-np.log(.002489189840420)); rng=np.random.default_rng(42); rng.normal(size=(132,3)); n0=unit(np.vstack([v,w])+.5*rng.normal(size=(132,3)))
def rhs(t,y):
 n,h=y.reshape(2,132,3); E,g,j=calc(n,True); return np.stack([np.cross(n,g-m*h/2),-np.cross(h,n)]).ravel()
for tol in [1e-7,1e-9]:
 s=solve_ivp(rhs,(0,10),np.stack([n0,n0]).ravel(),rtol=tol,atol=tol/100,max_step=.04,t_eval=np.linspace(0,10,501)); ns,hs=s.y.T.reshape(-1,2,132,3).transpose(1,0,2,3); ev=np.array([calc(n,True)[0] for n in ns]); local=m/2*(1-np.sum(ns*hs,axis=2)); eh=local.sum(1); ipr=(local**2).sum(1)/np.maximum(eh**2,1e-30); print(tol,s.success,'drift',np.max(abs(ev+eh-ev[0])),'hidden at 3,5,10',eh[[150,250,500]],'peak',eh.max(),'IPR at 3,5,10',ipr[[150,250,500]],'max site fraction final',local[-1].max()/eh[-1],'hidden motion',np.mean(np.sum((hs[-1]-hs[0])**2,axis=1)),'degree range',min(map(degree,ns)),max(map(degree,ns)),flush=True)
