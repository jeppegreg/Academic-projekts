import matplotlib.pyplot as plt
import numpy as np
from arrow import Arrow
from forest import Sim_forest
from robin import robin
def sim_many_arrows(n_arrows, forest_diameter, density, tree_radius):
    #simulate the forset:
    forest, R, N=Sim_forest(density, forest_diameter)
    #finds Robin
    pos=robin(forest, R, N, tree_radius)
    #lists for later plot
    all_Dist=[]
    collision=[]
    shot=0
    while shot<n_arrows:#continues until all arrows are shot
        distance, fin_pos=Arrow(forest,tree_radius, R, pos)#use the arrow function to shoot an arrow.
        #record the shots values in lists
        all_Dist.append(distance)
        collision.append(fin_pos)
        shot+=1
    #make the lust an array
    all_Dist=np.array(all_Dist)
    collision=np.array(collision)
    return forest, all_Dist, collision, R, n_arrows, pos, N
