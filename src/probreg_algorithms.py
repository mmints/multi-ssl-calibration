#!/usr/bin/env python3

import copy
import time
import numpy as np
import open3d as o3
from probreg import filterreg
from probreg import bcpd
from probreg import gmmtree
from probreg import cpd

source = o3.io.read_point_cloud("../data_pcd_bin/cepton-0.pcd")
target = o3.io.read_point_cloud("../data_pcd_bin/blickfeld-0.pcd")

source = source.voxel_down_sample(voxel_size=0.05)
target = target.voxel_down_sample(voxel_size=0.05)

print("source outlier")
cl, ind = source.remove_statistical_outlier(nb_neighbors=200, std_ratio=2.)
source = source.select_by_index(ind)

print("target outlier")
cl, ind = target.remove_statistical_outlier(nb_neighbors=200, std_ratio=2.)
target = target.select_by_index(ind)

source.paint_uniform_color([1, 0, 0])
target.paint_uniform_color([0, 1, 0])
o3.visualization.draw_geometries([source, target])

print("start registration")

# tf_param, _, _ = filterreg.registration_filterreg(source, target, maxiter=100) # MemoryError: std::bad_alloc
# tf_param, _, _ = bcpd.registration_bcpd(source, target) # TypeError: cannot unpack non-iterable CombinedTransformation object
# tf_param, _, _ = gmmtree.registration_gmmtree(source, target, 20) # does not terminate
tf_param, _, _ = cpd.registration_cpd(source, target) #

result = copy.deepcopy(source)
result.points = tf_param.transform(result.points)
print("done")

# draw result
# result.paint_uniform_color([0, 0, 1])
result.paint_uniform_color([0, 1, 0])
o3.visualization.draw_geometries([source, result])