# -*- coding: utf-8 -*-
"""
Created on Fri Apr 25 14:31:54 2025

@author: lucien
"""

import numpy as np
from matplotlib import pyplot as plt
from matplotlib.patches import Rectangle

SMALL_SIZE = 15
MEDIUM_SIZE = 10
BIGGER_SIZE = 35

plt.rc('font', size=SMALL_SIZE)          # controls default text sizes
plt.rc('axes', titlesize=SMALL_SIZE)     # fontsize of the axes title
plt.rc('axes', labelsize=SMALL_SIZE)    # fontsize of the x and y labels
plt.rc('xtick', labelsize=MEDIUM_SIZE)    # fontsize of the tick labels
plt.rc('ytick', labelsize=MEDIUM_SIZE)    # fontsize of the tick labels
plt.rc('legend', fontsize=MEDIUM_SIZE)    # legend fontsize
plt.rc('figure', titlesize=BIGGER_SIZE)  # fontsize of the figure title


n=200
listet1=np.linspace(-2,2,n)  
t2=1
gamma = 4/3
L=30

eig = np.zeros((n,2*L), dtype=np.float64)
eigp = np.zeros((n,4*L), dtype=np.float64)

for i in range(n):
    
    t1 = listet1[i]
    
    H = np.zeros((2*L,2*L))
    
    for k in range(L):
        H[2*k+1,2*k] = t1+gamma/2
        H[2*k,2*k+1] = t1-gamma/2
        if k < L-1:
            H[2*k+2,2*k+1] = t2
            H[2*k+1,2*k+2] = t2
    
    Hp = np.block([[H*0, H],[H.T,H*0]])
    
    
    eig[i,:] = np.abs(np.linalg.eig(H)[0])
    eigp[i,:] = np.abs(np.linalg.eigh(Hp)[0])


ax1 = plt.subplot(1,2,1)
ax2 = plt.subplot(1,2,2, sharey = ax1)
ax2.tick_params(labelleft=False, length=0)



for k in range(0,4*L):
    ax2.scatter(listet1,eigp[:,k],c="orange",s=5)
for k in range(0,2*L):
    ax1.scatter(listet1,eig[:,k],c="blue",s=5)
ax1.plot([-t2+gamma/2+0.06,t2+gamma/2-0.06],[-0.15,-0.15],linewidth=5,c='green')
ax1.plot([-t2-gamma/2+0.06,t2-gamma/2-0.06],[-0.1,-0.1],linewidth=5,c='green')
ax2.plot([-t2+gamma/2+0.06,t2+gamma/2-0.06],[-0.15,-0.15],linewidth=5,c='green')
ax2.plot([-t2-gamma/2+0.06,t2-gamma/2-0.06],[-0.1,-0.1],linewidth=5,c='green')

ax1.add_patch(Rectangle((-t2-gamma/2, -0.2), -1.2-(-t2-gamma/2), 3,facecolor ='red',alpha=0.5))
ax1.add_patch(Rectangle((1.2, -0.2), -1.2-(-t2-gamma/2), 3,facecolor ='red',alpha=0.5))
ax1.add_patch(Rectangle((t2-gamma/2, -0.2),2*t2-2*gamma , 3,facecolor ='red',alpha=0.5))
#plt.plot([-t2-gamma/2,-t2-gamma/2],[-0.15,4],linestyle='--',linewidth=2,c='black')
#plt.plot([-t2+gamma/2,-t2+gamma/2],[-0.15,4],linestyle='--',linewidth=2,c='black')
#plt.plot([t2-gamma/2,t2-gamma/2],[-0.15,4],linestyle='--',linewidth=2,c='black')
#plt.plot([t2+gamma/2,t2+gamma/2],[-0.15,4],linestyle='--',linewidth=2,c='black')
#plt.plot([-1.2,-1.2],[-0.15,4],linestyle='--',linewidth=2,c='red')
#plt.plot([1.2,1.2],[-0.15,4],linestyle='--',linewidth=2,c='red')
ax1.set_xlabel('$t_1$')
ax1.set_ylabel('$|E|$')
ax1.set_ylim(-0.2,2)

ax2.set_xlabel('$t_1$')

