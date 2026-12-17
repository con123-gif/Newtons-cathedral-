import numpy as np
from scipy.integrate import solve_ivp
exec(open('cathedral_rewire.py').read().split('# Controlled')[0])
q=np.array(q); Q=q@q.T; e=np.argwhere(np.triu(np.isclose(Q,p/2),1)); ei=np.argwhere(np.triu(np.isclose(v@v.T,1/np.sqrt(5)),1)); edges=np.vstack([ei,e+12]); A,B=edges.T
# Visible curvature only: no invented 600-cell curvature or independent hidden dynamics.
x=unit(np.vstack([v,w])+0.015*np.random.default_rng(42).normal(size=(132,3))); fixed=np.argmax(x[:12]@x[12:].T,axis=1)
def calc(n,dynamic):
 g=np.zeros_like(n); E=.5*np.sum(1-np.sum(n[A]*n[B],axis=1)); np.add.at(g,A,-.5*n[B]);np.add.at(g,B,-.5*n[A]);
 a,b,c=n[f].transpose(1,0,2); t=np.sum(a*np.cross(b,c),axis=1); d=1+np.sum(a*b+b*c+c*a,axis=1); ph=np.arctan2(t,d); E+=ph@ph
 for k,(dt,dd) in enumerate(zip([np.cross(b,c),np.cross(c,a),np.cross(a,b)],[b+c,c+a,a+b])):np.add.at(g,f[:,k],(2*ph/(t*t+d*d))[:,None]*(d[:,None]*dt-t[:,None]*dd))
 j=np.argmax(n[:12]@n[12:].T,axis=1) if dynamic else fixed; j=j+12; E+=.5*np.sum(1-np.sum(n[:12]*n[j],axis=1));g[:12]-=.5*n[j];np.add.at(g,j,-.5*n[:12]);return E,g,j
for dynamic in [False,True]:
 for tol in ([1e-7,1e-9] if dynamic else [1e-9]):
  def rhs(t,y):
   n=y.reshape(-1,3);return np.cross(n,calc(n,dynamic)[1]).ravel()
  s=solve_ivp(rhs,(0,1),x.ravel(),rtol=tol,atol=tol/10,t_eval=np.linspace(0,1,201),max_step=.01); ns=s.y.T.reshape(-1,132,3); vals=[calc(n,dynamic) for n in ns]; E=np.array([z[0] for z in vals]); js=np.array([z[2] for z in vals]); print(dynamic,tol,s.success,s.nfev,'energy',E[0], 'drift',np.max(abs(E-E[0])), 'degree error',max(abs(degree(n)-1) for n in ns),'switches sampled',np.count_nonzero(np.diff(js,axis=0)), 'norm error',np.max(abs(np.linalg.norm(ns,axis=2)-1)),flush=True)
  if not dynamic:ref=ns
  else:print('final rms difference',np.sqrt(np.mean(np.sum((ns[-1]-ref[-1])**2,axis=1))),flush=True)
