import numpy as np
def robin(forest,R, N, tree_radius):#we use the forest from earlier
    r=R/100
    attempts=0
    pos=[]
    while attempts<int(np.log(N)*2) and len(pos)==0:#we use log so that even for giant numbers we dont get unreasonably many attempts
        Trees=forest
        min_d=(tree_radius)**2#we use this min distance since robin has no width unlike the trees
        u=np.random.rand()#we use the same method to find a spot as in the forest
        theta=2*np.pi*np.random.rand()
        r_1=r*np.sqrt(u)
        candidate=np.array([r_1*np.cos(theta),r_1*np.sin(theta)])#we make a robin candidate from the vector
        diff=np.array(Trees)-candidate#we take the difference and check
        dist2=np.sum(diff**2,axis=1)
        if np.any(dist2<min_d):
            continue# if robin is in a tree we look at the next candidate
        pos=candidate
    if len(pos)==0:
        print("no space for robin")
    else:
        print("robin placed")
        print(pos)
    return pos


