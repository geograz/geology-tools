# -*- coding: utf-8 -*-
"""
Script creates a visualization of how the number pi can be approximated with
Monte-Carlo simulation.

Author: Dr. Georg H. Erharter
License: MIT License
"""

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.gridspec import GridSpec

rng = np.random.default_rng(seed=6)

r = 0  # number of points in circle
b = 0  # number of points outside of circle
n_simulations = 800

xin_s, yin_s, xout_s, yout_s, pi_s = [], [], [], [], []

for _ in range(n_simulations):
    x, y = rng.uniform(size=2)
    dist = np.sqrt(x**2+y**2)
    if dist > 1:
        b += 1
        xout_s.append(x)
        yout_s.append(y)
    else:
        r += 1
        xin_s.append(x)
        yin_s.append(y)
    n = r + b
    pi = (4*r)/n
    pi_s.append(pi)


fig = plt.figure(figsize=(4, 5.5))

gs = GridSpec(2, 1, height_ratios=[3, 1])

ax1 = fig.add_subplot(gs[0])

c = plt.Circle((0, 0), 1, facecolor='none', edgecolor='black',
               zorder=10, lw=2)
ax1.add_patch(c)

ax1.scatter(xin_s, yin_s, color='white', edgecolor='black',
            marker='v', s=20, label=f'inside = {r}')
ax1.scatter(xout_s, yout_s, color='white', edgecolor='black',
            s=20, label=f'outside = {b}')
ax1.set_xlim(left=0, right=1)
ax1.set_ylim(bottom=0, top=1)
ax1.set_aspect('equal')
ax1.legend(loc='lower left', framealpha=1)

ax2 = fig.add_subplot(gs[1])
ax2.plot(np.arange(n_simulations), pi_s, 'black')
ax2.axhline(np.pi, color='dimgrey', ls='--')
ax2.grid(alpha=0.5)
ax2.set_xlabel('number of simulations')
ax2.set_ylabel(r'$\pi$')
ax2.set_ylim(top=np.pi+0.6, bottom=np.pi-0.6)
ax2.set_xlim(left=0, right=n_simulations)

plt.tight_layout()
plt.savefig('MonteCarlo_pi.pdf')
