# -*- coding: utf-8 -*-
"""
Uncertainty estimation and quantification is increasingly important in geo-
scientific and geotechnical applications. One approach is to quantify
uncertainty in terms of the distance to the next source of information (e.g,
outcrop, well, geophysical profile etc.).

Given a set of wells, this code computes and visualizes a raster that contains
information about the distances from each raster point to the next well.
"""

import matplotlib.pyplot as plt
from mpl_toolkits.axes_grid1 import make_axes_locatable
import numpy as np
from scipy.spatial import Voronoi, voronoi_plot_2d
from shapely.geometry import LineString, Polygon, Point


###############################################################################
# function definitions

def compute_raster_extent(well_dict: dict, DIST: float) -> list:
    ''' computes the extent of the distance raster beyond the wells'''
    coords = np.array(list(well_dict.values()))
    x_coords, y_coords = coords[:, 0], coords[:, 1]
    # ll = lower left corner, ur = upper right corner
    ll = np.array([x_coords.min()-DIST, y_coords.min()-DIST])
    ur = np.array([x_coords.max()+DIST, y_coords.max()+DIST])

    return ll, ur


def compute_raster_coords(ll, ur, RESOLUTION) -> list:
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


###############################################################################
# static variables / constants and well dictionary

DIST = 30  # [m] extend of raster beyond wells
RASTER_RESOLUTION = 1  # [m]  resolution of raster
GRID_RESOLUTION = 50  # [m]  resolution of grid over map
SAVE_RASTER = False  # whether or not a .csv raster should be saved
SAVE_IMAGE = False  # whether or not an image of the distances should be saved

# dictionary with drillings: keys= drilling names, values= drilling coordinates
# exemplary drillings
WELLS = {'ED0': [110, 220],
         'ED1': [130, 230],
         'ED2': [100, 260],
         'ED3': [160, 280],
         'ED4': [105, 310],
         'ED5': [240, 225],
         'ED6': [130, 200],
         'ED7': [220, 300]}

###############################################################################
# computation of distances to wells

ll, ur = compute_raster_extent(WELLS, DIST)
extent_x, extent_y = ur[0] - ll[0], ur[1] - ll[1]
xs, ys = compute_raster_coords(ll, ur, RASTER_RESOLUTION)

# compute min distance between each raster point and all wells
dists = [distance(xs, ys, well) for well in list(WELLS.values())]
distance_raster = np.dstack(dists).min(axis=2)

# eventually save result as coordinates with scalar values
if SAVE_RASTER is True:
    distance_raster = np.vstack((xs.flatten(), ys.flatten(),
                                 distance_raster.flatten())).T
    np.savetxt(r'distance_raster.csv', distance_raster, delimiter=',')

###############################################################################
# computation of voronoi cells

coords_array = np.vstack(([v[0] for v in list(WELLS.values())],
                          [v[1] for v in list(WELLS.values())])).T

vor = Voronoi(coords_array)

# Define your line segment
line = LineString([(170, 170), (170, 340)])

# Prepare a list to store results
intersections = []

# Loop through each Voronoi region
for i, region_index in enumerate(vor.point_region):
    region = vor.regions[region_index]
    print(region)

    # # Skip open (infinite) regions
    # if -1 in region or len(region) == 0:
    #     continue

    # Get the vertices of the region
    polygon_coords = [vor.vertices[v] for v in region]
    poly = Polygon(polygon_coords)

    # Check intersection with the line
    if poly.intersects(line):
        inter = poly.intersection(line)
    
        # Handle case where intersection is a line segment or point
        if inter.length > 0:
            intersections.append({
                "point_index": i,  # index in the original points array
                "intersection": inter,
                "region_coords": polygon_coords
            })

# Sort the intersections along the line
intersections.sort(key=lambda x: line.project(x["intersection"].centroid))

# Output: List of regions intersected by the line, in order
for inter in intersections:
    segment = inter["intersection"]
    print(f"Line intersects region {inter['point_index']} from {segment.bounds[0:2]} to {segment.bounds[2:4]}")


###############################################################################
# result visualization

#######
# plot uncertainty distance map
fig, ax = plt.subplots(figsize=(6, 5))

# add raster image to plot
im = ax.imshow(distance_raster, cmap='Greys', origin='lower',
               extent=(ll[0]-RASTER_RESOLUTION/2, ur[0]+RASTER_RESOLUTION/2,
                       ll[1]-RASTER_RESOLUTION/2, ur[1]+RASTER_RESOLUTION/2))

# add distance contour lines to plot
CS = ax.contour(xs, ys, distance_raster, levels=np.arange(0, 1000, 15),
                colors='black', alpha=0.5, origin='lower', linewidths=.5,
                extent=(ll[0]-RASTER_RESOLUTION/2, ur[0]+RASTER_RESOLUTION/2,
                        ll[1]-RASTER_RESOLUTION/2, ur[1]+RASTER_RESOLUTION/2))

ax.clabel(CS, CS.levels, inline=True, fmt='%d')

# add well positions to plot
for i, d in enumerate(list(WELLS.values())):
    ax.scatter(d[0], d[1], color='grey', edgecolor='black', marker='D')
    ax.annotate(list(WELLS.keys())[i], (d[0]+1, d[1]+1))

ax.set_aspect('equal')

# draw grid over map
ax.set_xticks(np.arange(start=ll[0], stop=ur[0], step=GRID_RESOLUTION))
ax.set_yticks(np.arange(start=ll[1], stop=ur[1], step=GRID_RESOLUTION))
ax.grid(alpha=0.5)

ax.xaxis.set_ticklabels([])
ax.yaxis.set_ticklabels([])
ax.set_xlabel(f'{extent_x} m')
ax.set_ylabel(f'{extent_y} m')

# add colorbar to plot
divider = make_axes_locatable(ax)
cax = divider.append_axes("right", size="5%", pad=0.05)

cbar = plt.colorbar(im, cax=cax)
cbar.set_label('distance to drillings [m]')

plt.tight_layout()

# eventually save a visualization of the distance map
if SAVE_IMAGE is True:
    plt.savefig('distance_to_drilling.pdf')


#######
# plot voronoi cells
fig = voronoi_plot_2d(vor, show_vertices=False, line_colors='black',
                      line_width=2, point_size=2)
fig.set_size_inches(6, 5)

ax = plt.gca()
# add well positions to plot
for i, d in enumerate(list(WELLS.values())):
    ax.scatter(d[0], d[1], color='grey', edgecolor='black', marker='D',
               zorder=10)
    ax.annotate(list(WELLS.keys())[i], (d[0]+1, d[1]+1))

ax.set_xlim(left=ll[0], right=ur[0])
ax.set_ylim(bottom=ll[1], top=ur[1])
ax.set_aspect('equal')

# draw grid over map
ax.set_xticks(np.arange(start=ll[0], stop=ur[0], step=GRID_RESOLUTION))
ax.set_yticks(np.arange(start=ll[1], stop=ur[1], step=GRID_RESOLUTION))
ax.grid(alpha=0.5)

# ax.xaxis.set_ticklabels([])
# ax.yaxis.set_ticklabels([])
# ax.set_xlabel(f'{extent_x} m')
# ax.set_ylabel(f'{extent_y} m')

plt.tight_layout()
