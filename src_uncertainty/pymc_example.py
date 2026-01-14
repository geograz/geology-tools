'''
Script does an exemplary Bayesian linear regression for demonstration purposes.

example based on:
https://www.pymc.io/projects/docs/en/stable/learn/core_notebooks/GLM_linear.html

Point load data digitized from Thuro (2010) - "Empfehlung Nr. 5
“Punktlastversuche an Gesteinsproben“ des Arbeitskreises 3.3 “Versuchstechnik
Fels“ der Deutschen Gesellschaft für Geotechnik"

Author: Dr. Georg H. Erharter
License: MIT License
'''


import xarray as xr
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

import pymc as pm

from pymc import HalfCauchy, Model, Normal, sample


# point load and UCS data digitized from Thuro (2010) - "Empfehlung Nr. 5
# “Punktlastversuche an Gesteinsproben“ des Arbeitskreises 3.3 “Versuchstechnik
# Fels“ der Deutschen Gesellschaft für Geotechnik"
DATA_DF = pd.DataFrame({
    'I_s [N/mm^2]': [0, 1.52, 1.52, 1.71, 1.8, 1.88, 1.88, 1.9, 2.84, 3.05,
                     3.07, 3.08, 3.5, 3.62, 4.41, 4.58, 4.82, 5.52, 5.7],
    'sigma_u [N/mm^2]': [0, 20, 26, 28, 25, 31, 33, 27, 33, 48, 47, 42, 50, 53,
                         77, 81, 80, 82, 92]})


print(f"Running on PyMC v{pm.__version__}")

x, y = DATA_DF['I_s [N/mm^2]'].values, DATA_DF['sigma_u [N/mm^2]'].values

with Model() as model:  # model specifications in PyMC are wrapped in a with-statement
    # Define priors
    sigma = HalfCauchy("sigma", beta=10)
    intercept = Normal("Intercept", 0, sigma=20)
    slope = Normal("slope", 24, sigma=20)

    # Define likelihood
    likelihood = Normal("y", mu=intercept + slope * x, sigma=sigma,
                        observed=y)

    # Inference!
    # draw 4000 posterior samples using NUTS sampling
    idata = sample(4000, progressbar=False, cores=6,  nuts_sampler='nutpie')

x_model = np.linspace(0, 6, len(DATA_DF))
idata.posterior["y_model"] = idata.posterior["Intercept"] + idata.posterior["slope"] * xr.DataArray(x_model)

# collapse chain & draw into one axis and convert to ndarray
y_samples = idata.posterior["y_model"].stack(
    sample=("chain", "draw")).values

# Compute equal-tailed credible intervals
lower95, upper95 = np.quantile(y_samples, [0.025, 0.975], axis=1)

################
# result visualization
################


fig, ax = plt.subplots(nrows=1, ncols=1, figsize=(4, 4))

ax.scatter(DATA_DF['I_s [N/mm^2]'], DATA_DF['sigma_u [N/mm^2]'],
               color='grey', edgecolor='black', marker='s',
               label='data points')
ax.plot([0, 6], [0, 15.6*6], color='black',
            label='regression:\nUCS = $I_s$ * 15.6')
ax.set_xlim(left=0, right=6)
ax.set_ylim(bottom=0, top=100)
ax.grid(alpha=0.5)
ax.set_xlabel('$I_s$ [MPa]')
ax.set_ylabel('UCS [MPa]')
ax.legend()

plt.tight_layout()
plt.savefig('GU_BayesExample0.pdf')


# exemplary posterior distribution for one I_s value
I_s = 4.5
posterior = (idata.posterior["Intercept"] + idata.posterior["slope"] * I_s)[0]
p5, p50, p95 = np.percentile(posterior, [5, 50, 95])

fig, axs = plt.subplots(nrows=1, ncols=2, figsize=(8, 4))

axs[0].scatter(DATA_DF['I_s [N/mm^2]'], DATA_DF['sigma_u [N/mm^2]'],
               color='grey', edgecolor='black', marker='s',
               label='data points', zorder=10)
axs[0].fill_between(x_model, lower95, upper95, color="grey", alpha=0.4,
                    label="95% credible interval")
axs[0].axvline(x=I_s, ymin=0, ymax=1, ls='--', color='black')
axs[0].set_xlim(left=0, right=6)
axs[0].set_ylim(bottom=0, top=100)
axs[0].grid(alpha=0.5)
axs[0].set_xlabel('$I_s$ [MPa]')
axs[0].set_ylabel('UCS [MPa]')
axs[0].legend()

axs[1].hist(posterior, bins=25, color='grey', edgecolor='black', density=True)
axs[1].vlines((p5, p50, p95), ymin=0, ymax=0.35, color='black', lw=2)
axs[1].text(x=p5-0.2, y=0.36, s=round(p5, 1), ha='center')
axs[1].text(x=p50-0.2, y=0.36, s=round(p50, 1), ha='center')
axs[1].text(x=p95+0.2, y=0.36, s=round(p95, 1), ha='center')
axs[1].set_ylim(bottom=0, top=0.4)
axs[1].grid(alpha=0.5)
axs[1].set_xlabel('posterior distribution of\nUCS [MPa]')
axs[1].set_ylabel('probability density')

plt.tight_layout()
plt.savefig('GU_BayesExample1.pdf')
