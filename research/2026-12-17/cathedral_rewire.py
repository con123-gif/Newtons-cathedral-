import numpy as np
from itertools import permutations,product
from scipy.spatial import ConvexHull
p=(1+np.sqrt(5))/2
unit=lambda x:x/np.linalg.norm(x,axis=-1,keepdims=True)
v=unit(np.array([(0,s,t*p) for s,t in product([-1,1],repeat=2)]+[(t*p,0,s) for s,t in product([-1,1],repeat=2)]+[(s,t*p,0) for s,t in product([-1,1],repeat=2)]))
q=list(np.vstack([np.eye(4),-np.eye(4)]))+[np.array(s)/2 for s in product([-1,1],repeat=4)]
for perm in permutations(range(4)):
 if sum(perm[i]>perm[j] for i in range(4) for j in range(i+1,4))%2:continue
 for s in product([-1,1],repeat=3):q.append((np.array([0,s[0],s[1]*p,s[2]/p])/2)[list(perm)])
a,b,c,d=np.array(q).T
w=np.array([a*a+b*b-c*c-d*d,2*(b*c+a*d),2*(b*d-a*c)]).T
f=ConvexHull(v).simplices.copy()
for i,t in enumerate(f):
 if np.linalg.det(v[t])<0:f[i]=t[[0,2,1]]
def degree(n):
 a,b,c=n[f].transpose(1,0,2);return np.arctan2(np.einsum('ij,ij->i',a,np.cross(b,c)),1+np.sum(a*b+b*c+c*a,axis=1)).sum()/(2*np.pi)
# Controlled rigid rotation, not Hamiltonian evolution. Exact tie energy continuity via Lipschitz bound.
last=None; switches=0; energies=[]; deg=[]
for t in np.linspace(0,2*np.pi,10001):
 R=np.array([[np.cos(t),-np.sin(t),0],[np.sin(t),np.cos(t),0],[0,0,1]])
 n=v@R.T; dots=n@w.T; idx=np.argmax(dots,axis=1)
 if last is not None:switches+=np.count_nonzero(idx!=last)
 last=idx;energies.append(.5*np.sum(1-dots.max(axis=1)));deg.append(degree(n))
print('sites',len(v),len(w),'directions',len(np.unique(np.round(w,10),axis=0)))
print('argmax index changes',switches,'degree max error',max(abs(np.array(deg)-1)))
print('interface energy range',min(energies),max(energies),'max step',max(abs(np.diff(energies))))
