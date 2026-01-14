# -*- coding: utf-8 -*-
"""
Script creates a visualization of the rock cycle as a directed cyclic graph.

Author: Dr. Georg H. Erharter
License: MIT License
"""

from graphviz import Digraph

ENGINE = 'circo'  # circo dot

# Create a directed graph
rock_cycle = Digraph(comment='Rock Cycle', engine=ENGINE)

# Define nodes
nodes = [
    'Magma',
    'Igneous\nRocks',
    'Sediments',
    'Sedimentary\nRocks',
    'Metamorphic\nRocks',
    'Anthropogenic\nGround'
]

for node in nodes:
    rock_cycle.node(node)

# Define transformations (edges with process labels)
edges = [
    ('Magma', 'Igneous\nRocks', 'Cooling\nSolidification'),

    ('Sediments', 'Sedimentary\nRocks', 'Compaction\nCementation'),
    ('Sediments', 'Anthropogenic\nGround', 'Human\nModification'),

    ('Igneous\nRocks', 'Magma', 'Melting'),
    ('Igneous\nRocks', 'Sediments', 'Weathering\nErosion'),
    ('Igneous\nRocks', 'Metamorphic\nRocks', 'Heat\nPressure'),
    ('Igneous\nRocks', 'Anthropogenic\nGround', 'Human\nModification'),

    ('Sedimentary\nRocks', 'Magma', 'Melting'),
    ('Sedimentary\nRocks', 'Sediments', 'Weathering\nErosion'),
    ('Sedimentary\nRocks', 'Metamorphic\nRocks', 'Heat\nPressure'),
    ('Sedimentary\nRocks', 'Anthropogenic\nGround', 'Human\nModification'),

    ('Metamorphic\nRocks', 'Magma', 'Melting'),
    ('Metamorphic\nRocks', 'Sediments', 'Weathering\nErosion'),
    ('Metamorphic\nRocks', 'Anthropogenic\nGround', 'Human\nModification'),
]

for from_node, to_node, label in edges:
    rock_cycle.edge(from_node, to_node, label=label)

# Output and view
rock_cycle.render(f'rock_cycle_diagram_{ENGINE}', format='pdf', view=True)
