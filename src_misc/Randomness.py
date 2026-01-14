# -*- coding: utf-8 -*-
"""
Script creates creates a plot to visualize different statistics of random
fields / randomness in general.

Author: Dr. Georg H. Erharter
License: MIT License
"""

import gstools as gs
import numpy as np
import matplotlib.pyplot as plt


############################
# function definition
############################

def autocorrelation(y):
    '''Compute autocorrelation function'''
    y = y - np.mean(y)
    result = np.correlate(y, y, mode='full')
    result = result[result.size // 2:]  # keep non-negative lags
    result = result / result[0]  # normalize
    return result

def semivariogram(y, max_lag=None):
    '''Compute experimental semivariogram'''
    n = len(y)
    if max_lag is None:
        max_lag = n // 2
    gamma = np.zeros(max_lag)
    for h in range(1, max_lag):
        diffs = y[h:] - y[:-h]
        gamma[h] = 0.5 * np.mean(diffs ** 2)
    return gamma

############################
# static variables
############################

H_EXTENT = 1000
SEED = 0
LAG_DISTANCE_PLOT = 1000
MEAN = 30
STD = 5

############################
# data generation and processing
############################

x = np.linspace(0, H_EXTENT, H_EXTENT)  # horizontal extent
z = x  # vertical extent
X, Z = np.meshgrid(x, z)     # create meshgrid

# Create a Gaussian random field
rng = np.random.default_rng(seed=SEED)

# generate a new random field for the realization
model = gs.Gaussian(dim=2, var=STD, len_scale=15, angles=0)
srf = gs.SRF(model, mean=MEAN, seed=SEED)
coords = [X.ravel(), Z.ravel()]
field = srf(coords).reshape(X.shape)

# get a 1D sample from the random field
half = int(field.shape[1]/2)
data = field[half]
data_non_stat = data + np.linspace(0, 15, num=H_EXTENT)

autocorr = autocorrelation(data)
gamma = semivariogram(data, max_lag=len(data))


############################
# result plotting
############################
fig, axs = plt.subplots(2, 2, figsize=(7, 7))

axs[0][0].imshow(field, cmap='Greys')
axs[0][0].plot([0, field.shape[0]], [half, half], color='black', lw=4,
               label='1D data sample')
axs[0][0].legend()
axs[0][0].set_xlim(0, H_EXTENT)
axs[0][0].set_xlabel('X')
axs[0][0].set_ylabel('Y')

axs[0][1].plot(np.arange(len(data)), data, color='black',
               label='1D data sample', zorder=10)
axs[0][1].plot(np.arange(len(data_non_stat)), data_non_stat, color='grey',
               label='non stationary')
axs[0][1].legend()
axs[0][1].set_xlabel('X')
axs[0][1].set_ylabel('data')
axs[0][1].grid(alpha=0.5)

axs[1][0].plot(np.arange(LAG_DISTANCE_PLOT), autocorr[:LAG_DISTANCE_PLOT],
               markersize=3, color='black')
axs[1][0].set_xlabel('lag distance')
axs[1][0].set_ylabel('autocorrelation of data sample')
axs[1][0].grid(alpha=0.5)

axs[1][1].plot(np.arange(LAG_DISTANCE_PLOT), gamma[:LAG_DISTANCE_PLOT],
               color='black', markersize=3)
axs[1][1].set_xlabel('lag distance')
axs[1][1].set_ylabel('semivariance of data sample')
axs[1][1].grid(alpha=0.5)

fig.text(0.14, 0.92, "a", ha='center', va='bottom', fontsize=16)
fig.text(0.95, 0.92, "b", ha='center', va='bottom', fontsize=16)
fig.text(0.45, 0.45, "c", ha='center', va='bottom', fontsize=16)
fig.text(0.95, 0.10, "d", ha='center', va='bottom', fontsize=16)

plt.tight_layout()
plt.savefig('SC_Randomness.pdf')
