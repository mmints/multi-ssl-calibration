#!/usr/bin/env python3

"""
Brief Description:

The Livox-Mid100 SSL contains 3 separate Livox-Mid40 sensors.
Those are calibrated very precisely to each other.
Therefore it is possible to exploit this calibration as ground truth for the evaluation of the multi-ssl-calibration.
"""

import open3d as o3d
import numpy as np
import visualisation as vis
import preprocessing as pre

livox_left = o3d.io.read_point_cloud("../data_pcd/livoxLeft-0.pcd")
livox_center = o3d.io.read_point_cloud("../data_pcd/livoxMiddle-0.pcd")

for i in range(10):
    livox_left, livox_center = pre.get_intersecting_point_clouds(livox_left, livox_center)

livox_left.paint_uniform_color([1.0, 0.0, 0.0])
livox_center.paint_uniform_color([0.0, 1.0, 0.0])

#vis.draw([livox_left, livox_center])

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
    evaluation_result = o3d.pipelines.registration.evaluate_registration(livox_left, livox_center, 1.0, trans_metric)
    results_z.append(evaluation_result.inlier_rmse)
    i = i + 0.1

trans_metric[:][:] = clear[:][:]

# X
print("Calculate X Error Parameters")
i = -1.0
while i <= 1.0:
    trans_metric[1][3] = i
    evaluation_result = o3d.pipelines.registration.evaluate_registration(livox_left, livox_center, 1.0, trans_metric)
    results_x.append(evaluation_result.inlier_rmse)
    i = i + 0.1

trans_metric[:][:] = clear[:][:]

# Y
print("Calculate Y Error Parameters")
i = -1.0
while i <= 1.0:
    trans_metric[2][3] = i
    evaluation_result = o3d.pipelines.registration.evaluate_registration(livox_left, livox_center, 1.0, trans_metric)
    results_y.append(evaluation_result.inlier_rmse)
    i = i + 0.1

import csv
import matplotlib.pyplot as plt

f = open('../evaluation_results/metric.csv', 'w')
header = ['transformation', 'x', 'y', 'z']
writer = csv.writer(f)
writer.writerow(header)

i = -1.0
j = 0
while i <= 1.0:
    writer.writerow([i, results_x[j], results_y[j], results_z[j]])
    i += 0.1
    j += 1

#plt.plot(results_z, 'r+')
#plt.plot(results_x, 'g+')
#plt.plot(results_y, 'b+')

#plt.show()
