import numpy as np
from scipy.integrate import solve_ivp
from pathlib import Path
exec(Path('cathedral_autonomous.py').read_text().split('for dynamic in [False,True]:')[0])
# Candidate rotationally invariant Bloch surrogate, not native 8-state dynamics.
m=np.tanh(-np.log(.002489189840420))
rng=np.random.default_rng(42)
for amplitude in [.015,.5]:
 n0=unit(np.vstack([v,w])+amplitude*rng.normal(size=(132,3)))
 def rhs(t,y):
  n,h=y.reshape(2,132,3); E,g,j=calc(n,True)
  return np.stack([np.cross(n,g-m*h/2),-np.cross(h,n)]).ravel()
 sol=solve_ivp(rhs,(0,3),np.stack([n0,n0]).ravel(),rtol=1e-8,atol=1e-10,max_step=.02,t_eval=np.linspace(0,3,301))
 ns,hs=sol.y.T.reshape(-1,2,132,3).transpose(1,0,2,3)
 ev=np.array([calc(n,True)[0] for n in ns]); eh=m/2*np.sum(1-np.sum(ns*hs,axis=2),axis=1); et=ev+eh
 print(amplitude,sol.success,'visible',ev[0],ev[-1], 'hidden',eh[-1], 'max hidden',max(eh),'drift',max(abs(et-et[0])),'degree range',min(map(degree,ns)),max(map(degree,ns)),flush=True)
