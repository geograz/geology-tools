# -*- coding: utf-8 -*-
"""
Created on Wed Apr 16 18:21:16 2025

@author: GEr
"""

import matplotlib.pyplot as plt
from matplotlib.ticker import ScalarFormatter
import numpy as np
import pandas as pd


#######################
# load and preprocess data
#######################

DATA_FOLDER = r'C:\Users\GEr\Downloads\Database_CPT_PremstallerGeotechnik'
SAVE_FOLDER = r'C:\Users\GEr\Dropbox\Apps\Overleaf\Habilitation_CRC_style\Chapters\FundamentalsScience\Figures\plots'

CPT_ID = 1153  # ID of CPT that is used for demonstration purpose


df = pd.read_csv(fr'{DATA_FOLDER}\CPT_PremstallerGeotechnik_revised.csv',
                 low_memory=False)

# only use CPTu tests
df = df[df['test_type'] == 'CPTu']
df = df[df['Mod. SBTn (-)'] > 0]
df = df[df['Fr (%)'] > 0]

# # pick random 10 CPTs out of dataset
# rng = np.random.default_rng(seed=8)
# ids = rng.choice(df['ID'].unique(), size=50, replace=False)
# df = df[df['ID'].isin(ids)]

cpt = df[df['ID'] == CPT_ID]


#######################
# plots
#######################

#######################
# ---- distributions

# histogram
fig, ax = plt.subplots(figsize=(4, 3.5))

param = 'Qtn (-)'  # 'Fr (%)'
# Define log-spaced bins
min_bin = np.floor(np.log10(cpt[param].min()))
max_bin = np.ceil(np.log10(cpt[param].max()))
bins = np.logspace(min_bin, max_bin, num=22)

ax.hist(cpt[param], bins=bins, color='grey', edgecolor='black')
ax.set_xscale('log')

formatter = ScalarFormatter()
formatter.set_scientific(False)
formatter.set_useOffset(False)
ax.xaxis.set_major_formatter(formatter)

ax.set_xlim(left=1, right=1000)

ax.set_xlabel(param)
ax.set_ylabel('n values')
ax.set_title(f'CPT ID: {CPT_ID}')

plt.tight_layout()
plt.savefig(fr'{SAVE_FOLDER}\SC_histogram.pdf')
plt.close()


# boxplot and violinplot
fig, ax = plt.subplots(figsize=(4, 3.5))

# Positions for boxplot and violinplot
positions = [1, 2]

# Boxplot
ax.boxplot(np.log(cpt[param]), positions=[positions[0]], widths=0.6,
           patch_artist=True, boxprops=dict(facecolor='grey'),
           medianprops=dict(color='black', linewidth=2))
# Violinplot
vp = ax.violinplot(np.log(cpt[param]), positions=[positions[1]], widths=0.6,
                   showmeans=False, showmedians=True, showextrema=False)
for body in vp['bodies']:
    body.set_facecolor('grey')
    body.set_edgecolor('black')
    body.set_alpha(1)

if 'cmedians' in vp:
    vp['cmedians'].set_color('black')
    vp['cmedians'].set_linewidth(2)

ax.scatter(positions, np.full(2, np.median(np.log(cpt[param]))),
           color='white', edgecolor='black', s=100, zorder=10,
           label='median')

# Customizing
ax.set_xticks(positions)
ax.set_xticklabels(['Boxplot', 'Violinplot'])
ax.set_ylabel(param)
ax.set_title(f'CPT ID: {CPT_ID}')

ax.legend()

log_ticks = np.log([1, 10, 100, 1000])
tick_labels = ['1', '10', '100', '1000']
ax.set_yticks(log_ticks)
ax.set_yticklabels(tick_labels)

ax.grid(True, which='both', alpha=0.5)

plt.tight_layout()
plt.savefig(fr'{SAVE_FOLDER}\SC_box_violin.pdf')
plt.close()


# piecharts
fig, ax = plt.subplots(figsize=(4, 3.5))

labels, counts = np.unique(cpt['Mod. SBTn (-)'], return_counts=True)

labels = ['CCS', 'CC', 'CD', 'TC', 'TD', 'SC', 'SD']

colors = ['0.95', '0.8', '0.7', '0.6', '0.5', '0.4', '0.3'] * 4

ax.pie(counts, labels=labels, autopct='%1.0f%%', startangle=90,
       colors=colors)

ax.set_title(f'Soil Behavior Types of CPT {CPT_ID}\nacc. Robertson (2016)')

plt.tight_layout()
plt.savefig(fr'{SAVE_FOLDER}\SC_piechart.pdf')
plt.close()


# barcharts
fig, ax = plt.subplots(figsize=(4, 3.5))

ax.bar(x=np.arange(len(labels)), height=counts, color='grey',
       edgecolor='black')
# annotate
for i in range(len(counts)):
    ax.text(x=i, y=counts[i]+3, ha='center',
            s=f'{int(round(counts[i]/sum(counts)*100,0))} %')

ax.set_xticks(np.arange(len(labels)))
ax.set_xticklabels(labels)
ax.set_xlabel('Soil Behavior Types acc. Robertson (2016)')
ax.set_ylabel('n datapoints')

plt.tight_layout()
plt.savefig(fr'{SAVE_FOLDER}\SC_barchart.pdf')
plt.close()


#######################
# ---- pairwise data

# scatterplots
fig, ax = plt.subplots(figsize=(4, 4))

ax.scatter(cpt['Fr (%)'], cpt['Qtn (-)'], color='grey', edgecolor='black',
           alpha=0.5)

ax.set_xscale('log')
ax.set_yscale('log')

ax.yaxis.set_major_formatter(formatter)
ax.set_xticks([0.1, 1, 10])
ax.set_xticklabels(['0.1', '1', '10'])

ax.set_xlabel('Fr (%)')
ax.set_ylabel('Qtn (-)')

ax.set_xlim(left=0.1, right=10)
ax.set_ylim(bottom=1, top=1000)

ax.grid(alpha=0.5)

plt.tight_layout()
plt.savefig(fr'{SAVE_FOLDER}\SC_scatterplot.pdf')
plt.close()


# 2D histogram
fig, ax = plt.subplots(figsize=(4, 4))

ax.hist2d(np.log(cpt['Fr (%)']), np.log(cpt['Qtn (-)']), bins=10, cmap='Grays')

ax.set_xticks(np.log([0.1, 1, 10]))
ax.set_xticklabels(['0.1', '1', '10'])
ax.set_yticks(np.log([1, 10, 100, 1000]))
ax.set_yticklabels(['1', '10', '100', '1000'])

ax.set_xlabel('Fr (%)')
ax.set_ylabel('Qtn (-)')

plt.tight_layout()
plt.savefig(fr'{SAVE_FOLDER}\SC_2Dhistogram.pdf')
plt.close()

# hexbin plot
fig, ax = plt.subplots(figsize=(4, 4))

ax.hexbin(np.log(cpt['Fr (%)']), np.log(cpt['Qtn (-)']), gridsize=10,
          cmap='Grays')

ax.set_xticks(np.log([0.1, 1, 10]))
ax.set_xticklabels(['0.1', '1', '10'])
ax.set_yticks(np.log([1, 10, 100, 1000]))
ax.set_yticklabels(['1', '10', '100', '1000'])

ax.set_xlabel('Fr (%)')
ax.set_ylabel('Qtn (-)')

plt.tight_layout()
plt.savefig(fr'{SAVE_FOLDER}\SC_hexbin.pdf')
plt.close()


#######################
# ---- one-dimensional data

# lineplots incl. variants like stacked lineplots and fill-between

fig, axs = plt.subplots(nrows=1, ncols=2, figsize=(5, 6))

axs[0].plot(cpt['Qtn (-)'], cpt['Depth (m)'], color='black')
axs[1].plot(cpt['Fr (%)'], cpt['Depth (m)'], color='black')

axs[0].set_ylim(top=0, bottom=cpt['Depth (m)'].max())
axs[1].set_ylim(top=0, bottom=cpt['Depth (m)'].max())

axs[0].set_ylabel('Depth (m)')
axs[0].set_xlabel('Qtn (-)')
axs[1].set_xlabel('Fr (%)')

axs[0].grid(alpha=0.5)
axs[1].grid(alpha=0.5)

plt.tight_layout()

# scatterplot 1D

# Candlestick chart

#######################
# ---- gridded data
# maps / gridded data

# heatmaps


#######################
# ---- cyclic and orientation dependent data
# Stereonets

# Rose diagrams

# polar plots (e.g. to show anisotropy of tests)


#######################
# ---- multivariate data and special plots

# ternary diagrams

# radar charts

# parallel coordinates plot

