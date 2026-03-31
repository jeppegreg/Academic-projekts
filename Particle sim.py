import numpy as np
import torch as to
def dipole_sim(N):
    pos=to.rand(N,3)*10
    pos.requires_grad_(True)
    mom=to.rand(N,3)*2-1
    U=0
    for i in range(N):
        for j in range(i+1,N):
            r=pos[i]-pos[j]
            R=to.norm(r)
            r_dir=r/R
            pi=mom[i]
            pj=mom[j]
            Uij=1/(R**3)*(to.dot(pi,pj)-3*(to.dot(pi, r_dir)*to.dot(pj,r_dir)))
            U+=Uij
    U.backward()
    F=-pos.grad
    print(f"Potential Energy U: {U.item():.4f}")
    print("Forces F:")
    for i, f in enumerate(F):
        print(f"Dipole {i}: [{f[0]:.4f}, {f[1]:.4f}, {f[2]:.4f}]")
dipole_sim(5)
