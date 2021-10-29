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

# TODO: Read in all point clouds for all frame buffer times:

# TODO: 100ms

# TODO: 500ms

# TODO: 1000ms

# TODO: Execute Evaluation functions on each type of frame buffer time

# TODO: Perform Evaluation Experiments on all lasers as Target: VoxelSize vs. Runtime x Accuracy

# TODO: Evaluate Voxel Size

# TODO: Preprocessing variation in intersection calculation depth

# TODO: CSV for 18(or 15 without xeno) test cases : <FRAME_BUFFER_TIME>_<TARGET>_<SOURCE>_<VOXEL_S/INTER_D/MULTI_R>.csv
# e.g.D: 100ms_blickfeld_cepton_voxelsize.csv
