import numpy as np
import matplotlib.pyplot as plt
def Arrow(forest, tree_radius, R, pos):
    u=np.random.rand()#we make a random vector again, same method as in forest
    theta=u*2*np.pi
    v=np.array([np.cos(theta),np.sin(theta)])
    p=np.array([-v[1],v[0]])#we make a perpindicular vector
    rel_trees=forest-pos#shift the tree coordinates so they are relative to Robin
    d_parallel=np.dot(rel_trees,v)#we usethis to sort which trees we look at and to find the distance later
    d_perp=np.abs(np.dot(rel_trees,p))#we use this to find the distance again as well as sort which trees we look at.
    mask=(d_perp<=tree_radius) & (d_parallel>0)#this sorts so we only look at the trees in front of the arrow as well as within a tree radius of the arrow path.
    if np.any(mask):# only activates if there are any trees in the arrows path
        #compute exact distance to tree edge
        d_hit=d_parallel[mask]-np.sqrt(tree_radius**2-d_perp[mask]**2)
        #find the first tree hit
        min_idx=np.argmin(d_hit)
        travel_distance=d_hit[min_idx]
    final_pos = v * travel_distance+pos#shifts the final coordinates back to be in relation to the center of the forest
    return travel_distance, final_pos
    
    
