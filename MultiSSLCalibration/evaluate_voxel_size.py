#!/usr/bin/env python3

"""
This script collects data on how the voxel size interferes with the the point cloud size.
Two kinds of data is collected

1. Voxel size to point cloud size
2. Calculation time of the downsampling

In general, the timeout for the runtime is set to 15 seconds.
"""

import copy
import time
import csv
from decimal import *
from dataclasses import dataclass
import signal

import numpy as np
import open3d as o3d
import preprocessing as pp


@dataclass
class VoxelEvaluation:
    size: float
    point_count: int 
    time: float


# WTD Data Set
blickfeld = o3d.io.read_point_cloud("../data_xyz/blickfeld-0.xyz")
cepton = o3d.io.read_point_cloud("../data_xyz/cepton-0.xyz")
livox_1 = o3d.io.read_point_cloud("../data_xyz/livoxMiddle-0.xyz")
livox_2 = o3d.io.read_point_cloud("../data_xyz/livoxLeft-0.xyz")
livox_3 = o3d.io.read_point_cloud("../data_xyz/livoxRight-2.xyz")
livox = livox_1 + livox_2 + livox_3


def time_out_handle(signum, frame):
    print("Reach max!")
    raise Exception("Time Out!")

def get_point_count(pcd):
    return int(np.asarray(pcd.points).size/3) # Divide by 3 because it's always 3 coordinates


def evaluate_voxel_size(pcl, path):
    size = 2.0
    evaluation_results = []

    pcl = pp.remove_outlier(pcl)

    while size >= 0:
        print("Running (Voxel Size: " + str(size) + ")")

        start_time = time.time()
        pcl_down = pp.down_sampling(pcl, size)
        delta_time = time.time() - start_time

        print("Time: " + str(delta_time))

        point_count = get_point_count(pcl_down)
        print("point_count: " + str(point_count))

        
        evaluation_results.append(VoxelEvaluation(size, point_count, delta_time))
        size -= 0.1

    print("END AT VOXEL SIZE: " + str(size))

    print("Write to file: " + path)
    f = open(path, 'w')
    header = ['voxel_size', 'point_count', 'calculation_time']
    writer = csv.writer(f)
    writer.writerow(header)

    for entry in evaluation_results:
        writer.writerow([entry.size, entry.point_count, entry.time])
    f.close()

    print("DONE!")


evaluate_voxel_size(blickfeld, '../evaluation_results/voxel_size_blickfeld.csv')
evaluate_voxel_size(cepton, '../evaluation_results/voxel_size_cepton.csv')
evaluate_voxel_size(livox, '../evaluation_results/voxel_size_livox.csv')

# print("Blickfeld Count: ", get_point_count(blickfeld))
# print("Cepton Count: ", get_point_count(cepton))
# print("Livox Count: ", get_point_count(livox))

# blickfeld = pp.remove_outlier(blickfeld)
# cepton = pp.remove_outlier(cepton)
# livox = pp.remove_outlier(livox)

# print("Blickfeld Count: ", get_point_count(blickfeld))
# print("Cepton Count: ", get_point_count(cepton))
# print("Livox Count: ", get_point_count(livox))