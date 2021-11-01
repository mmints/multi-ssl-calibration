#!/usr/bin/env python3

"""
This Script runs several experiments to evaluate the runtime capabilities
and accuracy of the developed extrinsic calibration pipeline.
The experiments are performed on three different data sets that differ
in their frame buffer time (100ms, 500ms, 1000ms). Frame buffer timer
refers to the time in which data points of the sensors are accumulated to one point cloud.
Further all experiments are executed on every sensor selected as target.

There are three experiments:
1. Intersection Calculation Depth: Does a cleaner intersection calculation effect the accuracy
                                   positively without a major gain in runtime?

2. Voxel Size: How dose the voxel size, hence the data point density effect the accuracy and runtime?

3. Multiple Runs: Is it possible to achieve better results in accuracy by selecting a large Voxel Size
                  but execute the calibration process multiple times on the same inputs?

In general, the timeout for the runtime is set to 15 seconds.
All results are saved as CSV in the deirectory ../evaluation_results with following naming:
<FRAME_BUFFER_TIME>_<TARGET>_<SOURCE>_<VOXEL_S/INTER_D/MULTI_R>.csv
"""

import copy
import time
import numpy as np
import open3d as o3d
import visualisation as vis
import calibration as calib

# 100ms FIXME: Scip Xeno for now!
blickfeld_100ms = o3d.io.read_point_cloud("../data_campus/100ms/xyz/blickfeld-1.xyz")
cepton_100ms    = o3d.io.read_point_cloud("../data_campus/100ms/xyz/cepton-0.xyz")

livox_left_100ms    = o3d.io.read_point_cloud("../data_campus/100ms/xyz/livoxLeft-1.xyz")
livox_center_100ms  = o3d.io.read_point_cloud("../data_campus/100ms/xyz/livoxMiddle-1.xyz")
livox_right_100ms   = o3d.io.read_point_cloud("../data_campus/100ms/xyz/livoxRight-2.xyz")

livox_100ms = livox_left_100ms + livox_center_100ms + livox_right_100ms

# 500ms FIXME: Scip Xeno for now!
blickfeld_500ms = o3d.io.read_point_cloud("../data_campus/500ms/xyz/blickfeld-1.xyz")
cepton_500ms    = o3d.io.read_point_cloud("../data_campus/500ms/xyz/cepton-2.xyz")

livox_left_500ms    = o3d.io.read_point_cloud("../data_campus/500ms/xyz/livoxLeft-1.xyz")
livox_center_500ms  = o3d.io.read_point_cloud("../data_campus/500ms/xyz/livoxMiddle-1.xyz")
livox_right_500ms   = o3d.io.read_point_cloud("../data_campus/500ms/xyz/livoxRight-3.xyz")

livox_500ms = livox_left_500ms + livox_center_500ms + livox_right_500ms

# 1000ms FIXME: Scip Xeno for now!
blickfeld_1000ms = o3d.io.read_point_cloud("../data_campus/1000ms/xyz/blickfeld-1.xyz")
cepton_1000ms = o3d.io.read_point_cloud("../data_campus/1000ms/xyz/cepton-1.xyz")

livox_left_1000ms = o3d.io.read_point_cloud("../data_campus/1000ms/xyz/livoxLeft-1.xyz")
livox_center_1000ms = o3d.io.read_point_cloud("../data_campus/1000ms/xyz/livoxMiddle-1.xyz")
livox_right_1000ms = o3d.io.read_point_cloud("../data_campus/1000ms/xyz/livoxRight-3.xyz")

livox_1000ms = livox_left_1000ms + livox_center_1000ms + livox_right_1000ms

# Setting up colors
red = [1.0, 0.0, 0.0]
green = [0.0, 1.0, 0.0]
blue = [0.0, 0.0, 1.0]

blickfeld_100ms.paint_uniform_color(red)
blickfeld_500ms.paint_uniform_color(red)
blickfeld_1000ms.paint_uniform_color(red)

cepton_100ms.paint_uniform_color(green)
cepton_500ms.paint_uniform_color(green)
cepton_1000ms.paint_uniform_color(green)

livox_100ms.paint_uniform_color(blue)
livox_500ms.paint_uniform_color(blue)
livox_1000ms.paint_uniform_color(blue)

pcd_100ms = [blickfeld_100ms, cepton_100ms, livox_100ms]
pcd_500ms = [blickfeld_500ms, cepton_500ms, livox_500ms]
pcd_1000ms = [blickfeld_1000ms, cepton_1000ms, livox_1000ms]

"""
print("Display all input point clouds")

print("100ms: " + "Blickfeld: " + str(blickfeld_100ms.points) + " points; Cepton: " + str(cepton_100ms.points)
      + " points; Livox: " + str(livox_100ms.points) + "points")
vis.draw(pcd_100ms)

print("500ms: " + "Blickfeld: " + str(blickfeld_500ms.points) + " points; Cepton: " + str(cepton_500ms.points)
      + " points; Livox: " + str(livox_500ms.points) + "points")
vis.draw(pcd_500ms)

print("1000ms: " + "Blickfeld: " + str(blickfeld_1000ms.points) + " points; Cepton: " + str(cepton_1000ms.points)
      + " points; Livox: " + str(livox_1000ms.points) + "points")
vis.draw(pcd_1000ms)
"""

"""
ATTENTION!
I've just found out, that all data frames of 100ms, 500ms and 1000ms doesn't have major differences! 
The changes that I've done during the data recording didn't effect the frame buffer time of the
standalone application 'SoLIDARLib_Application'.

Hence following, the test will be executed only on one frame buffer time type.
100ms is selected as the main data set for the next steps.
"""
blickfeld = copy.deepcopy(blickfeld_100ms)
cepton = copy.deepcopy(cepton_100ms)
livox = copy.deepcopy(livox_100ms)

pcds = [blickfeld, cepton, livox]   # References to point cloud object

vis.draw(pcds)

target = livox

vertex_size = 0.5

start_time = time.time()
blickfeld_extr_param, blickfeld_error_before, blickfeld_error_after = calib.calibrate(blickfeld, cepton, vertex_size, 10)
print("--1 BLICKFELD -- RMSE - Before: " + str(blickfeld_error_before) + " - After: " + str(blickfeld_error_after))
print("---BLICKFELD %s seconds ---" % (time.time() - start_time))


start_time = time.time()
cepton_extr_param, cepton_error_before, cepton_error_after = calib.calibrate(livox, cepton, vertex_size, 10)
print("--1 CEPTON -- RMSE - Before: " + str(cepton_error_before) + " - After: " + str(cepton_error_after))
print("---CEPTON %s seconds ---" % (time.time() - start_time))

# Final Transform
blickfeld.transform(blickfeld_extr_param)
cepton.transform(cepton_extr_param)

vis.draw(pcds)

blickfeld_wtd = o3d.io.read_point_cloud("../data_xyz/blickfeld-0.xyz")
cepton_wtd    = o3d.io.read_point_cloud("../data_xyz/cepton-0.xyz")

livox_wtd_1 = o3d.io.read_point_cloud("../data_xyz/livoxMiddle-0.xyz")
livox_wtd_2 = o3d.io.read_point_cloud("../data_xyz/livoxLeft-0.xyz")
livox_wtd_3 = o3d.io.read_point_cloud("../data_xyz/livoxRight-2.xyz")
livox_wtd = livox_wtd_1 + livox_wtd_2 + livox_wtd_3

blickfeld_extr_param, blickfeld_error_before, blickfeld_error_after = calib.calibrate(cepton_wtd, blickfeld_wtd, vertex_size)
cepton_extr_param, cepton_error_before, cepton_error_after = calib.calibrate(livox_wtd, blickfeld_wtd, vertex_size)

print("--1 BLICKFELD -- RMSE - Before: " + str(blickfeld_error_before) + " - After: " + str(blickfeld_error_after))

blickfeld.transform(blickfeld_extr_param)
cepton.transform(cepton_extr_param)

vis.draw(pcds)

# TODO: Perform Evaluation Experiments on all lasers as Target: VoxelSize vs. Runtime x Accuracy

# TODO: Evaluate Voxel Size

# TODO: Preprocessing variation in intersection calculation depth

# TODO: CSV for 18(or 15 without xeno) test cases : <FRAME_BUFFER_TIME>_<TARGET>_<SOURCE>_<VOXEL_S/INTER_D/MULTI_R>.csv
# e.g.D: 100ms_blickfeld_cepton_voxelsize.csv
