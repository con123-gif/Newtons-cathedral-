import numpy as np
from scipy.integrate import solve_ivp
J=[np.array([[0,-1,0,0],[1,0,0,0],[0,0,0,-1],[0,0,1,0]]),np.array([[0,0,-1,0],[0,0,0,1],[1,0,0,0],[0,-1,0,0]])];J.append(J[0]@J[1]);Z=np.zeros((4,4));G=np.array([np.diag([1]*4+[-1]*4)]+[np.block([[Z,j],[-j,Z]]) for j in J]); I=np.eye(8);m=np.tanh(-np.log(.002489189840420))
def H(t,w):return (G[0]+2*(np.cos(w*t)*G[1]+np.sin(w*t)*G[2]))/2
for w in [0,.01,.1,1]:
 h=H(0,w);r=(I-2*m*h/np.sqrt(5))/8
 def rhs(t,y):
  a=y.reshape(8,8);b=H(t,w);return (-1j*(b@a-a@b)).ravel()
 s=solve_ivp(rhs,[0,10],r.astype(complex).ravel(),rtol=1e-10,atol=1e-12,t_eval=np.linspace(0,10,501));a=s.y.T.reshape(-1,8,8);hs=np.array([H(t,w) for t in s.t]);eq=(I-2*m*hs/np.sqrt(5))/8;exc=np.einsum('tij,tji->t',a-eq,hs).real;coh=np.linalg.norm(hs@a-a@hs,axis=(1,2));print(w,exc.max(),exc[-1],coh.max(),np.max(abs(np.linalg.eigvalsh(a)-np.linalg.eigvalsh(r))))
