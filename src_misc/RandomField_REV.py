# -*- coding: utf-8 -*-
"""
Created on Sat Dec 16 15:04:17 2023

@author: GEr
"""

import numpy as np
import matplotlib.pyplot as plt
import gstools as gs

RES = 10
H_EXTENT = 50  # [m]

# 1. Define the slope geometry
x = np.linspace(0, H_EXTENT, H_EXTENT*RES)  # horizontal extent
z = x  # vertical extent (depth)
X, Z = np.meshgrid(x, z)     # create meshgrid

# 2. Create a Gaussian random field (e.g., for friction angle)
mean_phi = 30      # mean friction angle (degrees)
std_phi = 10        # standard deviation

rng = np.random.default_rng(seed=4)

fig = plt.figure(figsize=(8, 8))

# generate a new random field for the realization
model = gs.Gaussian(dim=2, var=std_phi, len_scale=.5,
                    angles=0)
model = gs.Exponential(dim=2, var=std_phi, len_scale=.5,
                        angles=0)
srf = gs.SRF(model, mean=mean_phi, seed=4)
coords = [X.ravel(), Z.ravel()]
field = srf(coords).reshape(X.shape)
print(field.shape)

ax = fig.add_subplot(1, 1, 1)
im = ax.imshow(field, cmap='Greys')

ax.set_ylabel('depth [m]')

fig.colorbar(im, ax=ax, orientation='horizontal',
             label=r"friction angle $\varphi$ [°]")

plt.tight_layout()
plt.show()
# plt.savefig('GM_RandomField_REV.jpg', dpi=800)

center = int(field.shape[0]/2)

vals = []

for i in range(center):
    sample = field[center-i:center+i, center-i:center+i]
    vals.append(np.mean(sample))

fig, ax = plt.subplots()

ax.plot(range(len(vals)), vals)
plt.show()
