import numpy as np
import matplotlib.pyplot as plt
def Sim_forest(density, diameter):
    area=diameter**2*np.pi/4
    N=int(density*area)#calc the number of trees
    print("target:", N)
    R=diameter/2
    Tree_r=1
    min_d=(Tree_r*2)**2#we square the min distance between tree centers since we compare it to the distance between them squared
    Trees=[]
    max_attempts=50*N
    attempts=0
    while attempts<=max_attempts and len(Trees)<N: #continues until we are out of attempts or until we have hit the tree amounts
        attempts+=1
        u=np.random.rand()#makes a random amount between 0 and 1
        theta=2*np.pi*np.random.rand()#gives us a random angle
        r=R*np.sqrt(u)#the sqrt takes care of the fact that the tree density otherwise would fall with 1/r
        candidate=np.array([r*np.cos(theta),r*np.sin(theta)])#gives us a position candidate
        if Trees:
            diff=np.array(Trees)-candidate#calculates the distance between all the trees as a vector
            dist2=np.sum(diff**2,axis=1)#squares the vector to find the distance squared
            if np.any(dist2<min_d):#checks if candidate is inside a tree
                continue# if it is, we skip the candidate
        Trees.append(candidate)
    if len(Trees) < N:# if we ran out of attempts it prints this warning
        print("Advarsel: kunne ikke placere alle træer (for høj tæthed?)")
    Trees=np.array(Trees)
    return Trees, R, N




