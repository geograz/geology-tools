# -*- coding: utf-8 -*-
"""
Script plots various maps with data to visualize parameter interpolation
techniques and spatial uncertainty estimation techniques.

Uncertainty estimation and quantification is increasingly important in geo-
scientific and geotechnical applications. One approach is to quantify
uncertainty in terms of the distance to the next source of information (e.g,
outcrop, well, geophysical profile etc.).

Given a set of wells, this code computes and visualizes a raster that contains
information about the distances from each raster point to the next well.

Author: Dr. Georg H. Erharter
License: MIT License
"""

import matplotlib.pyplot as plt
from mpl_toolkits.axes_grid1 import make_axes_locatable
import numpy as np
import pandas as pd
from pykrige.ok import OrdinaryKriging
from rasterio.features import rasterize
from rasterio.transform import from_origin
from scipy.interpolate import griddata
from scipy.ndimage import map_coordinates
from shapely.geometry import LineString, MultiPoint
from shapely import voronoi_polygons


###############################################################################
# ---- function definitions

def compute_raster_extent(wells: pd.DataFrame, DIST: float) -> list:
    ''' computes the extent of the distance raster beyond the wells'''
    # ll = lower left corner, ur = upper right corner
    ll = np.array([wells['x'].min()-DIST, wells['y'].min()-DIST])
    ur = np.array([wells['x'].max()+DIST, wells['y'].max()+DIST])
    return ll, ur


def compute_raster_coords(ll: np.array, ur: np.array, RESOLUTION: int) -> list:
    ''' computes the coordinates of the raster points '''
    xs = np.linspace(ll[0], ur[0], num=int((ur[0] - ll[0]) / RESOLUTION))
    ys = np.linspace(ll[1], ur[1], num=int((ur[1] - ll[1]) / RESOLUTION))
    xs, ys = np.meshgrid(xs, ys)
    # return coordinates and shape of raster
    return xs, ys


def distance(x: float, y: float, well: list) -> float:
    ''' computes the distance between x-y coordinates and a well '''
    dist_x = np.abs(x - well[0])
    dist_y = np.abs(y - well[1])

    return np.sqrt(dist_x**2 + dist_y**2)


def inverse_distance_weighting(xy, z, xi, yi, power=2):
    '''simple custom inverse distance weighting implementation'''
    dist = np.sqrt((xi[..., None] - xy[:, 0])**2 + (yi[..., None] - xy[:, 1])**2)
    dist[dist == 0] = 1e-10  # prevent division by zero
    weights = 1 / dist**power
    weights /= np.sum(weights, axis=-1, keepdims=True)
    zi = np.sum(weights * z, axis=-1)
    return zi


def sample_raster_along_line(raster, extent, line, num_points=200):
    """
    Samples raster values along a shapely LineString.

    Parameters:
        raster (2D np.array): The raster data (e.g., interpolated surface).
        extent (tuple): (xmin, xmax, ymin, ymax) of the raster.
        line (shapely.geometry.LineString): Line along which to sample.
        num_points (int): Number of sample points along the line.

    Returns:
        distances (np.array): Distance along the line for each point.
        values (np.array): Raster values at those points.
    """
    xmin, xmax, ymin, ymax = extent
    nrows, ncols = raster.shape

    # Sample points along line
    line_length = line.length
    distances = np.linspace(0, line_length, num_points)
    points = [line.interpolate(d) for d in distances]

    # Convert spatial coords to raster indices
    xs = np.array([p.x for p in points])
    ys = np.array([p.y for p in points])

    col_coords = (xs - xmin) / (xmax - xmin) * (ncols - 1)
    row_coords = (ys - ymin) / (ymax - ymin) * (nrows - 1)
    row_coords = (nrows - 1) - row_coords  # flip Y (origin='lower')

    # Sample raster using bilinear interpolation
    values = map_coordinates(raster, [row_coords, col_coords], order=1)

    return distances, values


def add_wells_to_plot(wells: pd.DataFrame, ax,
                      add_values: bool = False) -> None:
    '''add well positions to a map'''
    for i in range(len(wells)):
        ax.scatter(wells.iloc[i]['x'], wells.iloc[i]['y'], color='grey',
                   edgecolor='black', marker='D', zorder=10)
        ax.annotate(wells.iloc[i]['name'], wells.iloc[i][['x', 'y']]+3)
        if add_values is True:
            ax.annotate(wells.iloc[i]['value'],
                        (wells.iloc[i]['x']+3, wells.iloc[i]['y']-3), va='top')


def draw_map_grid(ax, ll: np.array, ur: np.array,
                  resolution: float = 50) -> None:
    '''function draws custom grid over a map'''
    ax.set_xticks(np.arange(start=ll[0], stop=ur[0], step=resolution))
    ax.set_yticks(np.arange(start=ll[1], stop=ur[1], step=resolution))
    ax.grid(alpha=0.5)

    ax.set_xlabel('m')
    ax.set_ylabel('m')


def uncertainty_map(uncertainty_raster: np.array, iso_line_spacing: float,
                    df_WELLS: pd.DataFrame, colorbar_label: str,
                    filename: str) -> None:
    '''creates a 2D map of whatever uncertainty representing raster is given as
    input'''
    fig, ax = plt.subplots(figsize=(6, 5))

    # add raster image to plot
    im = ax.imshow(
        uncertainty_raster, cmap='Greys', origin='lower',
        extent=(ll[0]-RASTER_RESOLUTION/2, ur[0]+RASTER_RESOLUTION/2,
                ll[1]-RASTER_RESOLUTION/2, ur[1]+RASTER_RESOLUTION/2))

    # add distance contour lines to plot
    CS = ax.contour(
        xs, ys, uncertainty_raster,
        levels=np.arange(0, 1000, iso_line_spacing), colors='black', alpha=0.5,
        origin='lower', linewidths=.5,
        extent=(ll[0]-RASTER_RESOLUTION/2, ur[0]+RASTER_RESOLUTION/2,
                ll[1]-RASTER_RESOLUTION/2, ur[1]+RASTER_RESOLUTION/2))

    if iso_line_spacing.is_integer() is True:
        ax.clabel(CS, CS.levels, inline=True, fmt='%d')
    else:
        ax.clabel(CS, CS.levels, inline=True)

    add_wells_to_plot(df_WELLS, ax)

    ax.set_aspect('equal')

    draw_map_grid(ax, ll, ur, 30)

    # add colorbar to plot
    divider = make_axes_locatable(ax)
    cax = divider.append_axes("right", size="5%", pad=0.05)

    cbar = plt.colorbar(im, cax=cax)
    cbar.set_label(colorbar_label)

    plt.tight_layout()
    plt.savefig(filename)
    plt.close()


###############################################################################
# ---- static variables / constants

DIST = 30  # [m] extend of raster beyond wells
RASTER_RESOLUTION = 1  # [m]  horizontal resolution of raster
GRID_RESOLUTION = 30  # [m]  resolution of custom grid over map
SAVE_IMAGES = True  # whether or not an images should be saved
VALUE_RANGE = (0, 100)  # range of values to assign to wells
PLOT_PROFILE = True  # if a profile should be drawn through the maps
PROFILE = LineString([(140, 170), (100, 340)])  # profile line
N_SAMPLE_POINTS = 100  # points to sample along profile

###############################################################################
# ---- either define well dictionary or load real data

# dataframe with exemplary drillings
df_WELLS = pd.DataFrame({
    'name': ['ED0', 'ED1', 'ED2', 'ED3', 'ED4', 'ED5', 'ED6', 'ED7'],
    'x': [110, 130, 100, 160, 105, 240, 130, 220],
    'y': [220, 230, 260, 280, 310, 225, 200, 300],
    'value': [45,  6, 20, 72, 38, 12,  22, 79],
    })


###############################################################################
# ---- computation of distances to wells

ll, ur = compute_raster_extent(df_WELLS, DIST)
extent_x, extent_y = ur[0] - ll[0], ur[1] - ll[1]
xs, ys = compute_raster_coords(ll, ur, RASTER_RESOLUTION)

# compute min distance between each raster point and all wells
dists = [distance(xs, ys, well) for well in df_WELLS[['x', 'y']].values]
distance_raster = np.dstack(dists).min(axis=2)
print('distances to wells computed')

###############################################################################
# ---- computation of voronoi cells

vor = voronoi_polygons(MultiPoint(df_WELLS[['x', 'y']].values), ordered=True)

minx, miny = ll
maxx, maxy = ur
width = int((maxx - minx) / RASTER_RESOLUTION)
height = int((maxy - miny) / RASTER_RESOLUTION)

transform = from_origin(minx, maxy, RASTER_RESOLUTION, RASTER_RESOLUTION)

shapes = [(geom, value) for geom, value in zip(vor.geoms,
                                               df_WELLS['value'].values)]

voronoi_raster = rasterize(
    shapes,
    out_shape=(height, width),
    transform=transform,
    fill=0,  # value for areas not covered by any polygon
    dtype='int32'
)

voronoi_raster = np.flip(voronoi_raster, 0)
print('voronoi raster computed')

###############################################################################
# ---- computation of different interpolations

# 1. Linear Interpolation
linear_interp = griddata(df_WELLS[['x', 'y']].values, df_WELLS['value'].values,
                         (xs, ys), method='linear')
print('linear interpolation computed')

# 2. Inverse Distance Weighting
# NOTE: can be very memory intensive with high raster reslutions!
idw_interp = inverse_distance_weighting(
    df_WELLS[['x', 'y']].values, df_WELLS['value'].values, xs, ys)
print('Inverse Distance Weighting computed')

# 3. Ordinary Kriging
# NOTE: can be very memory intensive with high raster reslutions!
OK = OrdinaryKriging(
    df_WELLS['x'].values, df_WELLS['y'].values,
    df_WELLS['value'].values/max(VALUE_RANGE),
    variogram_model='linear', verbose=False, nlags=3)
kriging_interp, kriging_variance = OK.execute('grid', xs[0], ys[:, 0])

kriging_interp *= max(VALUE_RANGE)
kriging_std = np.sqrt(kriging_variance * max(VALUE_RANGE))
print('Ordinary Kriging computed')

###############################################################################
# ---- result visualization

#######
# plot uncertainty maps

uncertainty_map(distance_raster, 15, df_WELLS, 'distance to drillings [m]',
                'GU_distance_to_well.pdf')

uncertainty_map(kriging_std, 0.5, df_WELLS, 'kriging standard deviation',
                'GU_kriging_std.pdf')


#######
# plot interpolations
titles = ['Thiessen polygons', 'Linear Interpolation',
          'Inverse Distance Weighting', 'Ordinary Kriging']
datasets = [voronoi_raster, linear_interp, idw_interp, kriging_interp]


for i, (title, data) in enumerate(zip(titles, datasets)):
    fig, axs = plt.subplots(nrows=2, ncols=1, height_ratios=(5, 1),
                            figsize=(4.5, 6.5))

    im = axs[0].imshow(
        data, origin='lower', cmap='Greys',
        extent=(ll[0]-RASTER_RESOLUTION/2, ur[0]+RASTER_RESOLUTION/2,
                ll[1]-RASTER_RESOLUTION/2, ur[1]+RASTER_RESOLUTION/2),
        vmin=min(VALUE_RANGE), vmax=max(VALUE_RANGE))
    add_wells_to_plot(df_WELLS, axs[0], add_values=True)

    draw_map_grid(axs[0], ll, ur, resolution=GRID_RESOLUTION)

    axs[0].set_title(title)
    plt.colorbar(mappable=im, label='value', ax=axs[0],
                 orientation='horizontal')

    if title == 'Thiessen polygons':
        data = np.flip(data, 0)
    if PLOT_PROFILE is True:
        axs[0].plot(PROFILE.xy[0], PROFILE.xy[1], color='black', ls='--', lw=4)
        distances, values = sample_raster_along_line(
            raster=data, extent=(minx, maxx, miny, maxy), line=PROFILE,
            num_points=200)
        if title == 'Thiessen polygons':
            values = np.flip(values, 0)
        axs[1].plot(distances, values, color='black')
        axs[1].set_xlim(left=0, right=PROFILE.length)
        axs[1].set_ylim(bottom=min(VALUE_RANGE), top=max(VALUE_RANGE))
        axs[1].set_ylabel('value')
        axs[1].set_xlabel('distance along profile')

    plt.tight_layout()
    plt.savefig(f'GM_Param_Interp{i}.pdf')
    plt.close()
