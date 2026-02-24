# -*- coding: utf-8 -*-
"""
Created on Tue May 20 14:38:49 2025

@author: lucien
"""

import numpy as np
from matplotlib import pyplot as plt
from scipy import linalg


SMALL_SIZE = 20
MEDIUM_SIZE = 20
BIGGER_SIZE = 35

plt.rc('font', size=SMALL_SIZE)          # controls default text sizes
plt.rc('axes', titlesize=SMALL_SIZE)     # fontsize of the axes title
plt.rc('axes', labelsize=SMALL_SIZE)    # fontsize of the x and y labels
plt.rc('xtick', labelsize=MEDIUM_SIZE)    # fontsize of the tick labels
plt.rc('ytick', labelsize=MEDIUM_SIZE)    # fontsize of the tick labels
plt.rc('legend', fontsize=MEDIUM_SIZE)    # legend fontsize
plt.rc('figure', titlesize=BIGGER_SIZE)  # fontsize of the figure title

L = 30


ax1 = plt.subplot(1,2,1)
#ax2 = plt.subplot(1,3,2)
ax3 = plt.subplot(1,2,2)
#ax2.set_yticks([])
"""
t1 = 0.2
t2 = 1

H = np.zeros((L,L),dtype=np.complex128)
H2 =np.zeros((L,L),dtype=np.complex128)

for i in range(L-1):
    H[i,i+1] = t1
    H[i+1,i] = t2
for i in range(L):
    H2[i,(i+1)%L] = t1
    H2[(i+1)%L,i] = t2
    
eig = np.linalg.eig(H)[0]
eig2 = np.linalg.eig(H2)[0]

a = 1.5

n=50
Ereal = np.linspace(-a,a,n)
Eimag = np.linspace(-a,a,n)
lowsingval  =np.zeros((n,n))

for i in range(n):
    for j in range(n):
        Hp = H-(Ereal[i]+1j*Eimag[j])*np.eye(len(H))
        Hp = np.dot(Hp.conj().T,Hp)
        lowsingval[j,i] = -np.linalg.eigh(Hp)[0][0]


X, Y = np.meshgrid(Ereal, Eimag)
ax2.imshow(lowsingval,extent=(-a,a,-a,a),vmin=-0.01,vmax=0,interpolation='bilinear')
ax2.scatter(eig.real,eig.imag)
ax2.scatter(eig2.real,eig2.imag,c='Red')

"""

t1 = 0
t2 = 1

H = np.zeros((L,L),dtype=np.complex128)
H2 =np.zeros((L,L),dtype=np.complex128)

for i in range(L-1):
    H[i,i+1] = t1
    H[i+1,i] = t2
for i in range(L):
    H2[i,(i+1)%L] = t1
    H2[(i+1)%L,i] = t2
    
eig = np.linalg.eig(H)[0]
eig2 = np.linalg.eig(H2)[0]

a = 1.5

n=50
Ereal = np.linspace(-a,a,n)
Eimag = np.linspace(-a,a,n)
lowsingval  =np.zeros((n,n))

for i in range(n):
    for j in range(n):
        Hp = H-(Ereal[i]+1j*Eimag[j])*np.eye(len(H))
        Hp = np.dot(Hp.conj().T,Hp)
        lowsingval[j,i] = -np.linalg.eigh(Hp)[0][0]


X, Y = np.meshgrid(Ereal, Eimag)
ax1.imshow(lowsingval,extent=(-a,a,-a,a),vmin=-0.01,vmax=0,interpolation='bilinear')
ax1.scatter(eig.real,eig.imag)
ax1.scatter(eig2.real,eig2.imag,c='Red')
ax1.scatter(0,0.5,c='forestgreen')



ax1.set_xlabel('Re$(E)$')
#ax2.set_xlabel('Re(E)')
ax1.set_ylabel('Im$(E)$')

listet= np.linspace(0,150,n)


for m in range(6):
    
    L = 15*(m+1)
    
    t1 = 0
    t2 = 1
    
    H = np.zeros((L,L),dtype=np.complex128)
    H2 = np.zeros((L,L),dtype=np.complex128)
    
    for i in range(L-1):
        H[i,i+1] = t1
        H[i+1,i] = t2
    for i in range(L):
        H2[i,(i+1)%L] = t1
        H2[(i+1)%L,i] = t2
        
    
    E = 0+0.5*1j
    
    Hp = H-E*np.eye(len(H))
    Hp = np.dot(Hp.conj().T,Hp)
    psi = np.linalg.eigh(Hp)[1][:,0]
    
    listex = np.zeros(n)
    threshold_crossed = False
    threshold_time = None
    
    for i in range(n):
        psip = (np.dot(linalg.expm(-1j*H*listet[i]),psi)*np.exp(1j*E*listet[i])-psi)
        listex[i] = linalg.norm(psip)
        
        # Check if threshold is crossed for the first time
        if not threshold_crossed and listex[i] > 0.01:
            threshold_crossed = True
            threshold_time = listet[i]
    
    ax3.set_ylim(0,1.2)
    # Store the plot object to get its color
    line, = ax3.plot(listet, listex, label='$L='+str((m+1)*15)+'$',linewidth=2.5)
    line_color = line.get_color()
    
    # Draw vertical line at threshold crossing time with same color
    if threshold_time is not None:
        ax3.axvline(x=threshold_time, color=line_color, linestyle='--', alpha=0.7,linewidth=2.5)
    
    ax3.set_xlabel('time')
    ax3.set_ylabel('$\mathcal{E}_{\psi_E}$')
    ax3.legend()

plt.tight_layout()
'''
listet =np.linspace(0,500,n)

psi = np.array([np.exp(1j*i-(i-L/4)**2/L*2) for i in range(L)])

listepsi = listet*0
for i in range(n):
    listepsi[i] = linalg.norm(np.dot(linalg.expm(1j*H*listet[i]),psi))
ax2.plot(listet,listepsi)
#ax2.plot(psi.real)
#ax2.plot(np.dot(linalg.expm(1j*H*2),psi).real)
'''