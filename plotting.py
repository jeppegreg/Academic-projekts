import matplotlib.pyplot as plt
import numpy as np
from manyArrows import sim_many_arrows
import time
t=time.time()
#simulate and get results
forest, all_Dist, collision, R, n_arrows, pos, N= sim_many_arrows(1000, 2000, 0.005, 1)
idx=np.argmax(all_Dist)#find the arrow that travelled the farthest
end=collision[idx]#finds its final position
avg_dist=np.mean(all_Dist)#finds the average travel distance of the arrows
#plots the forest and the longets arrow
plt.figure(figsize=(6, 6))
plt.scatter(forest[:,0], forest[:,1], s=5)
circle = plt.Circle((0, 0), R, fill=False)
plt.gca().add_artist(circle)
plt.gca().set_aspect("equal")
plt.title("Cirkelformet skov")
plt.plot([pos[0], end[0]],
    [pos[1], end[1]],
    color='red', linestyle=':', linewidth=0.5, label="Arrow path")
plt.annotate("",
    xy=end, xytext=[0,0],
    arrowprops=dict(arrowstyle="->", color="red", lw=2))
plt.title(f"Forest with {N} trees and longest shot in sim")
plt.xlabel("[m]")
plt.ylabel("[m]")
plt.legend()
plt.savefig("forest with shot")
#plots a histogram of the arrow travel distances.
plt.show()
plt.figure(figsize=(8,5))
plt.hist(all_Dist, bins=100, color='skyblue', edgecolor='black')
plt.axvline(x=avg_dist, color="red", linestyle=":", label=f"avg_dist={avg_dist:.4g}")
plt.xlabel("Arrow travel distance")
plt.ylabel("Amount")
plt.title(f"Distribution of arrow travel distances ({n_arrows} arrows, with {int(R)} radius forest)")
plt.legend()
plt.savefig("arrow_hist")
plt.show()
print(time.time()-t)
