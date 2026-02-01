# -*- coding: utf-8 -*-
"""
Script plots exemplary anisotropic random fields of a slope model.

Author: Dr. Georg H. Erharter
License: MIT License
"""

import numpy as np
import matplotlib.pyplot as plt
import gstools as gs

RES = 2
H_EXTENT = 180  # [m]

# 1. Define the slope geometry
x = np.linspace(0, H_EXTENT, H_EXTENT*RES)  # horizontal extent
z = np.linspace(0, 65, 65*RES)  # vertical extent (depth)
X, Z = np.meshgrid(x, z)     # create meshgrid

# 2. Create a Gaussian random field (e.g., for friction angle)
mean_phi = 30      # mean friction angle (degrees)
std_phi = 5        # standard deviation

rng = np.random.default_rng(seed=4)

fig = plt.figure(figsize=(10, 2.5))

for i in range(3):
    # generate a new random field for the realization
    model = gs.Gaussian(dim=2, var=std_phi, len_scale=[7*RES, 2*RES],
                        angles=np.deg2rad(rng.normal(-30, 8)))
    srf = gs.SRF(model, mean=mean_phi, seed=i)
    coords = [X.ravel(), Z.ravel()]
    field = srf(coords).reshape(X.shape)

    ax = fig.add_subplot(1, 3, 1+i)
    im = ax.imshow(field, cmap='Greys')

    # mask out part of slope
    x_s = [0*RES, 65*RES, 100*RES, 0]
    y_s = [20*RES, 20*RES, -1, -1]
    ax.fill(x_s, y_s, facecolor='white', edgecolor='white')

    ax.set_ylim(top=-10*RES)
    if i == 0:
        ax.set_ylabel('depth [m]')
    else:
        ax.get_yaxis().set_visible(False)

    ax.set_xticks([0, 45*RES, 90*RES, 135*RES, 180*RES])
    ax.set_xticklabels([0, 45, 90, 135, 180])

    ax.set_yticks([0, 30*RES, 60*RES])
    ax.set_yticklabels([0, 30, 60])

    fig.colorbar(im, ax=ax, orientation='horizontal',
                 label=r"eff. friction angle $\varphi$' [°]")

plt.tight_layout()
plt.savefig('GU_MC_RandomField.jpg', dpi=1200)
