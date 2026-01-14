# -*- coding: utf-8 -*-
"""
Script creates a visualization of 4 different types of statistical
distributions.

Author: Dr. Georg H. Erharter
License: MIT License
"""

import numpy as np
import matplotlib.pyplot as plt
import scipy.stats as stats

# Define distributions and their parameters
DISTRIBUTIONS = {
    "Uniform": {"func": np.random.uniform, "params": {"low": 0, "high": 1},
                "pdf_params": {"loc": 0, "scale": 1}, 'name': 'uniform'},
    "Norm": {"func": np.random.normal, "params": {"loc": 0, "scale": 1},
             "pdf_params": {"loc": 0, "scale": 1}, 'name': 'normal'},
    "Log-Norm": {"func": np.random.lognormal, "params": {"mean": 0, "sigma": 0.5},
                 "pdf_params": {"s": 1, "scale": np.exp(0)}, 'name': 'log-normal'},
    "Expon": {"func": np.random.exponential, "params": {"scale": 1},
              "pdf_params": {"loc": 0, "scale": 1}, 'name': 'exponential'}
}

# Number of samples
num_samples = 10000

# Create subplots
num_distributions = len(DISTRIBUTIONS)
fig = plt.figure(figsize=(7, 6))


# Generate and plot each distribution
for i, (name, dist) in enumerate(DISTRIBUTIONS.items()):
    data = dist["func"](size=num_samples, **dist["params"])
    ax = fig.add_subplot(2, 2, i+1)
    ax.hist(data, bins=30, density=True, alpha=0.6, color='grey',
            edgecolor='black')
    ax.set_title(dist['name'])
    # ax.set_xlabel("Value")
    ax.set_ylabel("probability density")

    # Create secondary y-axis for CDF
    ax_cdf = ax.twinx()
    ax_cdf.set_ylabel("Cumulative Probability", color='grey')
    ax_cdf.tick_params(axis='y', labelcolor='grey')
    ax_cdf.set_ylim(bottom=0)

    # Overlay theoretical PDF and CDF if available
    dist_name = name.lower().replace("-", "")
    if hasattr(stats, dist_name):
        x_min, x_max = min(data), max(data)
        x = np.linspace(x_min * abs(x_min), x_max * abs(x_max), 1000)

        # PDF
        pdf = getattr(stats, dist_name).pdf(x, **dist["pdf_params"])
        ax.plot(x, pdf, 'black', lw=2, label='PDF')

        # CDF
        cdf = getattr(stats, dist_name).cdf(x, **dist["pdf_params"])
        ax_cdf.plot(x, cdf, 'black', lw=2, ls='--', label='CDF')

    x_min_plot = x_min - (x_max - x_min) * 0.05
    x_max_plot = x_max + (x_max - x_min) * 0.05
    ax.set_xlim(left=x_min_plot, right=x_max_plot)
    ax_cdf.set_xlim(left=x_min_plot, right=x_max_plot)

    # ax.legend(loc='upper left')
    # ax_cdf.legend(loc='upper right')

plt.tight_layout()
plt.savefig('SC_DistributionTypes.pdf')

