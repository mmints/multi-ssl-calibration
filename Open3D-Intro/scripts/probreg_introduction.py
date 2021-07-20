#!/usr/bin/env python3

import open3d as o3d

# FIXME: There is a bug in the probreg package that makes it impossible to load point clouds in xyz format.
# A simple convert to .pcd makes it possible to read in the data, but the current listening is not correct.
# There is an open issue on it: https://github.com/neka-nat/probreg/issues/71

source = o3d.io.read_point_cloud("../../data_xyz/blickfeld-0.xyz")
print(source)

o3d.visualization.draw_geometries([source])

# FIXME: Only after importing any module from probreg
from probreg import cpd

# FIXME: Does not work
source = o3d.io.read_point_cloud("../../data_xyz/blickfeld-0.xyz")
print(source)
o3d.visualization.draw_geometries([source])

# Works, but probably wrong point cloud representation in .pcd file
source = o3d.io.read_point_cloud("../../data_xyz/blickfeld-0.pcd")
print(source)
o3d.visualization.draw_geometries([source])