# -*- coding: utf-8 -*-
"""
Created on Mon Apr 14 14:32:37 2025

@author: GEr
"""

import matplotlib.pyplot as plt
import numpy as np


def Vermeer2002_eq6(gamma, D, d, phi, c):
    '''function computes the required tunnel face pressure (p_f) [kPa] for open
    face tunneling according to equation 6 of Vermeer et al. (2002).

    gamma... ground unit weight [kN/m³]
    D... (equivalent) tunnel diameter [m]
    d... advance length [m]
    phi... effective friction angle [°]
    c... effective cohesion [kN/m²]

    Vermeer, P.A., Ruse, N., Marcher, T., 2002. Tunnel Heading Stability in
    Drained Ground. Felsbau 20 (6), 8–18.
    '''

    term1 = (2+3*(d/D)**(6*np.tan(np.radians(phi))))/(18*np.tan(np.radians(phi)))-0.05
    term2 = c / np.tan(np.radians(phi))
    p_f = gamma * D * term1 - term2

    return p_f


SIZE = 1000  # number of datapoints to create (i.e. Monte-Carlo simulations)

rng = np.random.default_rng(seed=4)

gamma = rng.normal(21, 3, size=SIZE)
D = 7.5
d = 1.5
phi = rng.normal(30, 5, size=SIZE)
c = rng.normal(20, 5, size=SIZE)

p_fs = Vermeer2002_eq6(gamma, D, d, phi, c)
n_unstable = len(np.where(p_fs > 0)[0])
print(f'{n_unstable} of {SIZE} simulations show unstable face conditions')

######################
# plot results
fig, ax = plt.subplots(figsize=(5, 4))

ax.hist(p_fs, bins=30, density=False, color='grey', edgecolor='black')
ax.axvline(x=0, color='black', ls='--', lw=2)

ax.text(x = 2, y=85, s='unstable', rotation=90, ha='center')
ax.text(x = -2, y=85, s='stable', rotation=90, ha='center')

ax.set_xlabel('required tunnel face pressure $P_f$ [kPa]')
ax.set_ylabel('n simulations')

plt.tight_layout()
plt.savefig('GU_MC_Vermeer_example.pdf')

