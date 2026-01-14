# -*- coding: utf-8 -*-
"""
Script creates a visualization of the Lorenz attractor.

Author: Dr. Georg H. Erharter
License: MIT License
"""

import matplotlib.pyplot as plt
import numpy as np


def lorenz(xyz, *, s=10, r=28, b=2.667):
    """
    Parameters
    ----------
    xyz : array-like, shape (3,)
       Point of interest in three-dimensional space.
    s, r, b : float
       Parameters defining the Lorenz attractor.

    Returns
    -------
    xyz_dot : array, shape (3,)
       Values of the Lorenz attractor's partial derivatives at *xyz*.
    """
    x, y, z = xyz
    x_dot = s*(y - x)
    y_dot = r*x - y - x*z
    z_dot = x*y - b*z
    return np.array([x_dot, y_dot, z_dot])


dt = 0.001
num_steps = 100000

xyzs = np.empty((num_steps + 1, 3))  # Need one more for the initial values
xyzs[0] = (0., 1, 25)  # Set initial values
# Step through "time", calculating the partial derivatives at the current point
# and using them to estimate the next point
for i in range(num_steps):
    xyzs[i + 1] = xyzs[i] + lorenz(xyzs[i]) * dt

# Plot
fig, ax = plt.subplots(figsize=(5, 4))

ax.plot(xyzs[:, 0], xyzs[:, 2], color='black', lw=0.2)
ax.set_xlabel('$X$')
ax.set_ylabel('$Z$')

ax.set_xticks([-15, 0, 15])
ax.set_yticks([0, 25, 50])

ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)
ax.spines['bottom'].set_visible(False)
ax.spines['left'].set_visible(False)

plt.tight_layout()
plt.savefig('GE_lorenz.pdf')
