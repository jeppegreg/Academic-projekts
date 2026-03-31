import matplotlib.pyplot as plt
import numpy as np

def genmap(x,y):
    map=np.zeros((y,x))
    #lav target punkt
    u=np.random.randint()+0.2
    v=np.random.randint()+0.2
    map[int(y*v/3),int(x*u/3)]=1
    return map

def next(map):
    y,x=
    if 


