#!/usr/bin/env python3

"""
UPDATE (Nov. 1st 21):
The evaluation cannot be performed as planned because the recorded data do not differ in their frame rate.
In addition, experiments have found that the sampled scene has an impact on the accuracy of the calibration.
Now this will be investigated.
"""

"""
This Script runs several experiments to evaluate the runtime capabilities
and accuracy of the developed extrinsic calibration pipeline.
The experiments are performed on two different data sets that differ
in their scenery. Further all experiments are executed on every sensor selected as target.

There are three experiments:
1. Intersection Calculation Depth: Does a cleaner intersection calculation effect the accuracy
                                   positively without a major gain in runtime?

2. Voxel Size: How dose the voxel size, hence the data point density effect the accuracy and runtime?

3. Multiple Runs: Is it possible to achieve better results in accuracy by selecting a large Voxel Size
                  but execute the calibration process multiple times on the same inputs?

In general, the timeout for the runtime is set to 15 seconds.
All results are saved as CSV in the deirectory ../evaluation_results with following naming:
<DATA_SET>_<TARGET>_<SOURCE>_<VOXEL_S/INTER_D/MULTI_R>.csv e.g.: campus_blickfeld_cepton_voxelsize.csv
"""

import copy
import time
import numpy as np
import open3d as o3d
import visualisation as vis
import calibration as calib

# FIXME: For both Data Sets: Skip Xeno for now!

# Campus Data Set
blickfeld_campus     = o3d.io.read_point_cloud("../data_campus/100ms/xyz/blickfeld-1.xyz")
cepton_campus        = o3d.io.read_point_cloud("../data_campus/100ms/xyz/cepton-0.xyz")
livox_left_campus    = o3d.io.read_point_cloud("../data_campus/100ms/xyz/livoxLeft-1.xyz")
livox_center_campus  = o3d.io.read_point_cloud("../data_campus/100ms/xyz/livoxMiddle-1.xyz")
livox_right_campus   = o3d.io.read_point_cloud("../data_campus/100ms/xyz/livoxRight-2.xyz")
livox_campus = livox_left_campus + livox_center_campus + livox_right_campus

# WTD Data Set
blickfeld_wtd = o3d.io.read_point_cloud("../data_xyz/blickfeld-0.xyz")
cepton_wtd    = o3d.io.read_point_cloud("../data_xyz/cepton-0.xyz")
livox_wtd_1   = o3d.io.read_point_cloud("../data_xyz/livoxMiddle-0.xyz")
livox_wtd_2   = o3d.io.read_point_cloud("../data_xyz/livoxLeft-0.xyz")
livox_wtd_3   = o3d.io.read_point_cloud("../data_xyz/livoxRight-2.xyz")
livox_wtd = livox_wtd_1 + livox_wtd_2 + livox_wtd_3

# Variables for Evaluation
target = None
vertex_size = 0.5

# TODO: Perform Evaluation Experiments on all lasers as Target: VoxelSize vs. Runtime x Accuracy

# TODO: Evaluate Voxel Size

# TODO: Preprocessing variation in intersection calculation depth

# TODO: CSV for all test cases : <DATA_SET>_<TARGET>_<SOURCE>_<VOXEL_S/INTER_D/MULTI_R>.csv
