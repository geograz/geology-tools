# -*- coding: utf-8 -*-
"""
Created on Tue Apr 15 10:49:18 2025

@author: GEr

EXPERIMENTAL!!!
"""

import numpy as np
import matplotlib.pyplot as plt
import scipy.stats as stats

# Observed UCS test data (in MPa)
data = np.array([6, 7, 8, 9, 12])
n = len(data)
sample_mean = np.mean(data)
sample_std = np.std(data, ddof=1)

# Prior belief: mean = 3 MPa, std = 1 MPa
mu_prior = 3
sigma_prior = 1

# Assume known observation std for simplicity (could also be inferred)
# Here we take the sample std as a fixed known observation noise
sigma_obs = sample_std

# Analytical Bayesian update for Normal-Normal model
# Posterior mean and variance (conjugate prior setup)
posterior_variance = 1 / (n / sigma_obs**2 + 1 / sigma_prior**2)
posterior_mean = posterior_variance * (sample_mean * n / sigma_obs**2 + mu_prior / sigma_prior**2)
posterior_std = np.sqrt(posterior_variance)

# x-axis for plotting
x = np.linspace(0, 15, 1000)

# Plot prior, likelihood, and posterior
plt.figure(figsize=(10, 6))
plt.plot(x, stats.norm.pdf(x, mu_prior, sigma_prior), label="Prior (mean=2 MPa)", linestyle='--')
plt.plot(x, stats.norm.pdf(x, sample_mean, sigma_obs / np.sqrt(n)), label="Likelihood (data-driven)", linestyle=':')
plt.plot(x, stats.norm.pdf(x, posterior_mean, posterior_std), label="Posterior", linewidth=2)
plt.axvline(sample_mean, color='gray', linestyle=':', label=f"Sample Mean ({sample_mean:.2f} MPa)")
plt.axvline(posterior_mean, color='red', linestyle='--', label=f"Posterior Mean ({posterior_mean:.2f} MPa)")
plt.axvline(mu_prior, color='blue', linestyle='--', label=f"Prior Mean ({mu_prior:.2f} MPa)")

plt.title("Bayesian Inference for UCS Estimation")
plt.xlabel("UCS (MPa)")
plt.ylabel("Density")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()
