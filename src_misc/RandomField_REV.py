# -*- coding: utf-8 -*-
"""
Script creates a plot to visualize random fields and the determination of
representative elementary volumes for parameters.

Author: Dr. Georg H. Erharter
License: MIT License
"""

import numpy as np
from matplotlib.colors import ListedColormap
from matplotlib.lines import Line2D
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import gstools as gs

RES = 10
H_EXTENT = 100  # [m]
SEED = 1
MIN, MAX = 25, 35

x = np.linspace(0, H_EXTENT, H_EXTENT*RES)  # horizontal extent
z = x  # vertical extent (depth)
X, Z = np.meshgrid(x, z)     # create meshgrid

# 2. Create a Gaussian random field (e.g., for friction angle)
mean_phi = 30      # mean friction angle (degrees)
std_phi = 5        # standard deviation

rng = np.random.default_rng(seed=SEED)

# generate a new random field for the realization
model = gs.Gaussian(dim=2, var=std_phi, len_scale=1,
                    angles=0)
srf = gs.SRF(model, mean=mean_phi, seed=SEED)
coords = [X.ravel(), Z.ravel()]
field = srf(coords).reshape(X.shape)
field = np.where(field > 30, MAX, MIN)

print(field.shape)
cmp=ListedColormap(['lightgrey', 'grey'])
custom_lines = [Line2D([0], [0], color='lightgrey', lw=4),
                Line2D([0], [0], color='grey', lw=4)]


fig, axs = plt.subplots(nrows=1, ncols=2, figsize=(10, 4.5))

axs[0].imshow(field, cmap=cmp)

ticks = np.arange(H_EXTENT*RES+1, step=RES*10)
axs[0].set_xticks(ticks)
axs[0].set_xticklabels((ticks/RES).astype(int))
axs[0].set_yticks(ticks)
axs[0].set_yticklabels((ticks/RES).astype(int))

axs[0].set_xlabel('[m]')
axs[0].set_ylabel('[m]')
axs[0].legend(custom_lines, [f'{MIN}°', f'{MAX}°'], framealpha=1)

center = int(field.shape[0]/2)

vals = []

for i in range(center):
    sample = field[center-i:center+i, center-i:center+i]
    vals.append(np.mean(sample))
    if i % 100 == 0:
        i+=1
        rect = patches.Rectangle((center-i, center-i), i*2, i*2, linewidth=2,
                                 edgecolor='black', facecolor='none')
        axs[0].add_patch(rect)

axs[1].plot(range(len(vals)), vals, color='black')
pts = np.arange(len(vals), step=100)+1
print(np.array(vals)[pts])
axs[1].scatter(pts, np.array(vals)[pts], color='black', marker='s')
axs[1].grid(alpha=0.5)

ticks = np.arange(center+1, step=RES*10)
axs[1].set_xticks(ticks)
axs[1].set_xticklabels((ticks/RES*2).astype(int))
axs[1].set_xlabel('sampling window edge length [m]')
axs[1].set_ylabel(r"average friction angle $\varphi$' [°]")

plt.tight_layout()
plt.savefig('GM_RandomField_REV.pdf', dpi=600)
