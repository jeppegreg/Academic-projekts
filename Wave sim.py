import numpy as np
from matplotlib import pyplot as plt
from matplotlib import animation
from tqdm import tqdm

def model(dx, Lx, Nit=100):
    M=slice(1,-1)
    L=slice(0,-2)
    R=slice(2, None)
    # define difference functions
    def Dx0 (h,dx):
        return 1/dx*(h[R]-h[M])

    def Dx1 (u,dx):
        return 1/dx*(u[M]-u[L])
    
    #parameters in SI units
    g=9.81
    depth=10.
    epsilon=0.01
    rho=1000
    c=np.sqrt(g*depth)
    Nx=int(Lx/dx)
    dt=0.01*dx/c
    eta=np.zeros((Nx+1))
    for i in range(len(eta)):
        if i*dx>=445 and i*dx<555:
            eta[i]=1
    eta1D=np.zeros((Nit+1,Nx+1))
    u=np.zeros((Nx+1))
    t=0
    iteration=0
    speed=[]
    counter=0
    print(c,"model phase speed")
    print(np.sqrt(g*(depth+1)),"supposed start speed")
    APE=np.array([0.5*g*rho*np.sum(eta[:]**2)*dx])
    for iteration in tqdm(range(Nit)):
        h=eta+depth
        u_t=-g*Dx0(h,dx)
        u[M]+=u_t*dt
        u[0]=0
        u[-2]=0
        u[-1]=0
        #update h and eta
        u_x=Dx1(u, dx)
        h_x=Dx0(h, dx)
        eta_t=u_x*h[M]+u[M]*h_x 
        eta[M]+=-eta_t*dt
        eta[M]=eta[M]*(1-epsilon)+epsilon*1/4*(eta[L]+eta[R])
        #update eta boundary conditions
        eta[0]=eta[1]
        eta[-1]=eta[-2]
        eta1D[iteration]=eta
        #look at speed
        Leta=eta1D[iteration, :(int(Lx/dx))//2].copy
        center=np.argmax(Leta)
        if iteration*dt>=counter*0.1:
            speed.append(np.array([(445-center*dx)/(iteration*dt),iteration*dt]))
            counter+=1

        APE=np.append(APE,0.5*g*rho*np.sum(eta1D[iteration,:]**2)*dx)
        t+=dt 
        iteration+=1
    speed=np.array(speed)
    return eta1D.T, speed, dt, APE, dx, Lx

gen1, speed, dt, APE, dx, Lx=model(1, 1000, 8000)

fig, ax=plt.subplots()
ax.set_xlim(0, Lx)
ax.set_ylim(-0.5, 1.1)
ax.set_xlabel("[m]")
ax.set_ylabel(r"$\eta$ [m]")
ax.set_title("Wave simulation")
frames=np.arange(0,gen1.shape[1],10 )
frames=tqdm(frames)
x=np.arange(len(gen1[:,0]))*dx
line, =ax.plot(x, gen1[:,0])  # create the line once

def animate(n):
    line.set_ydata(gen1[:,n])   # update y-data only
    line.set_label(f"time: {n*dt:.4g} [s] ")
    ax.legend()
    return line,                 

ani2D=animation.FuncAnimation(
    fig,animate,frames=frames,interval=1)
ani2D.save("animation2D.gif")
plt.close(fig)
fig2, ax2 = plt.subplots()

ax2.plot(speed[:,1], speed[:,0], label="left-going phase speed")
ax2.axhline(np.sqrt(9.81*10), color='r', linestyle='--', label='Theory')
ax2.set_xlabel("Time [s]")
ax2.set_ylabel("Phase speed [m/s]")
ax2.set_title("Phase speed over time")
ax2.legend()
plt.savefig("speed_graph.png")
plt.close(fig2)

fig2, ax2 = plt.subplots()
startenergy=0.5*9.82*110
ax2.plot(np.arange(len(APE))*dt, APE/1000, label="total potential energy")
plt.axhline(startenergy, color='b', linestyle="--", label="start energy")
ax2.set_xlabel("Time [s]")
ax2.set_ylabel("Energy [kJ]")
ax2.set_title("Available potential energy over time")
ax2.legend()
plt.savefig("Egraph.png")

gen1, speed, dt, APE, dx, Lx=model(0.5, 1000, 16000)

fig, ax=plt.subplots()
ax.set_xlim(0, Lx)
ax.set_ylim(-0.5, 1.1)
ax.set_xlabel("[m]")
ax.set_ylabel(r"$\eta$ [m]")
ax.set_title("Wave simulation")
frames=np.arange(0,gen1.shape[1],20 )
frames=tqdm(frames)
x=np.arange(len(gen1[:,0]))*dx
line, =ax.plot(x, gen1[:,0])  # create the line once

def animate(n):
    line.set_ydata(gen1[:,n])   # update y-data only
    line.set_label(f"time: {n*dt:.4g} [s] ")
    ax.legend()
    return line,                 

ani2D=animation.FuncAnimation(
    fig,animate,frames=frames,interval=1)
ani2D.save("animation2D2.gif")
plt.close(fig)
fig2, ax2 = plt.subplots()

ax2.plot(speed[:,1], speed[:,0], label="left-going phase speed")
ax2.axhline(np.sqrt(9.81*10), color='r', linestyle='--', label='Theory')
ax2.set_xlabel("Time [s]")
ax2.set_ylabel("Phase speed [m/s]")
ax2.set_title("Phase speed over time")
ax2.legend()
plt.savefig("speed_graph2.png")
plt.close(fig2)

fig2, ax2 = plt.subplots()
startenergy=0.5*9.82*110
ax2.plot(np.arange(len(APE))*dt, APE/1000, label="total potential energy")
plt.axhline(startenergy, color='b', linestyle="--", label="start energy")
ax2.set_xlabel("Time [s]")
ax2.set_ylabel("Energy [kJ]")
ax2.set_title("Available potential energy over time")
ax2.legend()
plt.savefig("Egraph2.png")

