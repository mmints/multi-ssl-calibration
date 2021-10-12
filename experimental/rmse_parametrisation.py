#!/usr/bin/env python3

# The Root Mean Square Error delivers a value.
# In the context of Point Cloud Registration,
# this value has no expressiveness.

import open3d as o3d
import numpy as np
import copy

def draw(pcd_list):
    o3d.visualization.draw_geometries(pcd_list,
                                    zoom=0.02,
                                    front=[-0.88207343240636815, 0.23772630073755963, 0.40673414631732574],
                                    lookat=[11.940487878864165, -0.58109376005067859, -1.6723159874529427],
                                    up=[0.43057972625745072, 0.056464467922324971, 0.90078458201631517])

source = o3d.io.read_point_cloud("../data_xyz/livoxMiddle-0.xyz")
target = o3d.io.read_point_cloud("../data_xyz/livoxMiddle-0.xyz")

source.paint_uniform_color([1.0, 0.0, 0.0])
target.paint_uniform_color([0.0, 1.0, 0.0])

trans_metric = np.asarray([[1.0, 0.0, 0.0, 0.0],    # Z-Axis form Camera View
                           [0.0, 1.0, 0.0, 0.0],    # X-Axis
                           [0.0, 0.0, 1.0, 0.0],    # Y-Axis
                           [0.0, 0.0, 0.0, 1.0]])

clear = np.asarray([[1.0, 0.0, 0.0, 0.0],    # Z-Axis form Camera View
                           [0.0, 1.0, 0.0, 0.0],    # X-Axis
                           [0.0, 0.0, 1.0, 0.0],    # Y-Axis
                           [0.0, 0.0, 0.0, 1.0]])

results_z = []
results_x = []
results_y = []

# Z
print("Calculate Z Error Parameters")
i = -1.0
while i <= 1.0:
    trans_metric[0][3] = i
    evaluation_result = o3d.pipelines.registration.evaluate_registration(source, target, 1.0, trans_metric)
    results_z.append(evaluation_result.inlier_rmse)
    i = i + 0.1

# X
print("Calculate X Error Parameters")
i = -1.0
while i <= 1.0:
    trans_metric[1][3] = i
    evaluation_result = o3d.pipelines.registration.evaluate_registration(source, target, 1.0, trans_metric)
    results_x.append(evaluation_result.inlier_rmse)
    i = i + 0.1

# Y
print("Calculate Y Error Parameters")
i = -1.0
while i <= 1.0:
    trans_metric[2][3] = i
    evaluation_result = o3d.pipelines.registration.evaluate_registration(source, target, 1.0, trans_metric)
    results_y.append(evaluation_result.inlier_rmse)
    i = i + 0.1


import matplotlib.pyplot as plt
plt.plot(results_z, 'r+')
plt.plot(results_x, 'g+')
plt.plot(results_y, 'b+')

plt.show()