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
<DATA_SET>_<SOURCE>_<TARGET>_<VOXEL_S/INTER_D/MULTI_R>.csv e.g.: campus_blickfeld_cepton_voxelsize.csv
"""

import copy
import time
import csv
from decimal import *
from dataclasses import dataclass
import signal

import numpy as np
import open3d as o3d
import visualisation as vis
import calibration as calib

import statistics


@dataclass
class VoxelEvaluationResult:
    size: float
    error: float
    time: float


@dataclass
class IntersectionDepthEvaluationResult:
    depth: int
    error: float
    time: float
    size: float


@dataclass
class MultiCalibEvaluationResults:
    error: float
    time: float
    size: float


# Campus Data Set
# blickfeld_campus = o3d.io.read_point_cloud("../data_campus/100ms/xyz/blickfeld-1.xyz")
# cepton_campus = o3d.io.read_point_cloud("../data_campus/100ms/xyz/cepton-0.xyz")
# livox_left_campus = o3d.io.read_point_cloud("../data_campus/100ms/xyz/livoxLeft-1.xyz")
# livox_center_campus = o3d.io.read_point_cloud("../data_campus/100ms/xyz/livoxMiddle-1.xyz")
# livox_right_campus = o3d.io.read_point_cloud("../data_campus/100ms/xyz/livoxRight-2.xyz")
# livox_campus = livox_left_campus + livox_center_campus + livox_right_campus

# WTD Data Set
blickfeld_wtd = o3d.io.read_point_cloud("../data_xyz/blickfeld-0.xyz")
cepton_wtd = o3d.io.read_point_cloud("../data_xyz/cepton-0.xyz")
livox_wtd_1 = o3d.io.read_point_cloud("../data_xyz/livoxMiddle-0.xyz")
livox_wtd_2 = o3d.io.read_point_cloud("../data_xyz/livoxLeft-0.xyz")
livox_wtd_3 = o3d.io.read_point_cloud("../data_xyz/livoxRight-2.xyz")
livox_wtd = livox_wtd_1 + livox_wtd_2 + livox_wtd_3

def time_out_handle(signum, frame):
    print("Reach max!")
    raise Exception("Time Out!")


def evaluate_voxel_size(source, target, path):
    size = 1.0
    evaluation_results = []

    while size >= 0.05:
        print("Running (Voxel Size: " + str(size) + ")")

        start_time = time.time()
        calib_result = calib.calibrate(source, target, size)
        delta_time = time.time() - start_time
        print("Time: " + str(delta_time))
        evaluation_results.append(VoxelEvaluationResult(size, calib_result.error_after, delta_time))
        size -= 0.025

    print("END AT VOXEL SIZE: " + str(size))

    print("Write to file: " + path)
    f = open(path, 'w')
    header = ['voxel_size', 'error', 'calculation_time']
    writer = csv.writer(f)
    writer.writerow(header)

    for entry in evaluation_results:
        writer.writerow([entry.size, entry.error, entry.time])
    f.close()

    print("DONE!")

def multi_run_evaluation(source, target, runs, path):

    size = 2.0
    evaluation_results = []

    while size >= 0:
        print("Running (Voxel Size: " + str(size) + ")")

        error = []
        runtime = []

        for run in range(0, runs):

            start_time = time.time()
            calib_result = calib.calibrate(source, target, size)
            delta_time = time.time() - start_time
            print("Time: " + str(delta_time))
            print("Error: " + str(calib_result.error_after))

            error.append(calib_result.error_after)
            runtime.append(delta_time)

        error_median = statistics.median(error)
        runtime_median = statistics.median(runtime)

        print(f"Voxel size: {size}")
        print(f"Median error {error_median} - {len(error)} calculations where made")
        print(f"Median runtime {runtime_median} - {len(runtime)} calculations where made")

        evaluation_results.append(VoxelEvaluationResult(size, error_median, runtime_median))
        size -= 0.1

        print("END AT VOXEL SIZE: " + str(size))

    print("Write to file: " + path)
    f = open(path, 'w')
    header = ['voxel_size', 'error', 'calculation_time']
    writer = csv.writer(f)
    writer.writerow(header)

    for entry in evaluation_results:
        writer.writerow([entry.size, entry.error, entry.time])
    f.close()

    print("DONE!")

    

def evaluate_intersection_depth(source, target, voxel_size, path):
    depth = 0
    evaluation_results = []

    while depth <= 10:
        print("Running (Depth: " + str(depth) + ")")
        start_time = time.time()
        calib_result = calib.calibrate(source, target, voxel_size, depth)
        delta_time = time.time() - start_time
        print("Time: " + str(delta_time))
        evaluation_results.append(IntersectionDepthEvaluationResult(depth, calib_result.error_after, delta_time, voxel_size))
        depth += 1

    print("END")

    print("Write to file: " + path)
    f = open(path, 'w')
    header = ['depth', 'error', 'calculation_time', 'voxel_size']
    writer = csv.writer(f)
    writer.writerow(header)

    for entry in evaluation_results:
        writer.writerow([entry.depth, entry.error, entry.time, entry.size])
    f.close()

    print("DONE!")


def evaluate_multi_run(source, target, voxel_size, max_time, path):
    evaluation_results = []

    signal.signal(signal.SIGALRM, time_out_handle)
    signal.alarm(max_time)

    temp_source = copy.deepcopy(source)

    try:
        while True:
            start_time = time.time()
            calib_result = calib.calibrate(temp_source, target, voxel_size)
            delta_time = time.time() - start_time
            print("Time: " + str(delta_time))
            evaluation_results.append(MultiCalibEvaluationResults(calib_result.error_after, delta_time, voxel_size))
            temp_source.transform(calib_result.extrinsic_parameters)
    except Exception as exc:
        print(exc)

    print("END")

    print("Write to file: " + path)
    f = open(path, 'w')
    header = ['calculation_time', 'error', 'voxel_size']
    writer = csv.writer(f)
    writer.writerow(header)

    for entry in evaluation_results:
        writer.writerow([entry.time, entry.error, entry.size])
    f.close()

    print("DONE!")


evaluation_result_path = "../evaluation_results_fine/"

# def campus_voxel_size():
#     # Target: Livox
#     print("Blickfeld Livox")
#     evaluate_voxel_size(blickfeld_campus, livox_campus, evaluation_result_path + 'campus_blickfeld_livox_voxel_size.csv')
#     print("Cepton Livox")
#     evaluate_voxel_size(cepton_campus, livox_campus, evaluation_result_path + 'campus_cepton_livox_voxel_size.csv')

#     # Target: Cepton
#     print("Blickfeld Cepton")
#     evaluate_voxel_size(blickfeld_campus, cepton_campus, evaluation_result_path + 'campus_blickfeld_cepton_voxel_size.csv')
#     print("Livox Cepton")
#     evaluate_voxel_size(livox_campus, cepton_campus, evaluation_result_path + 'campus_livox_cepton_voxel_size.csv')

#     # Target: Blickfeld
#     print("Cepton Blickfeld")
#     evaluate_voxel_size(cepton_campus, blickfeld_campus, evaluation_result_path + 'campus_cepton_blickfeld_voxel_size.csv')
#     print("Livox Blickfeld")
#     evaluate_voxel_size(livox_campus, blickfeld_campus, evaluation_result_path + 'campus_livox_blickfeld_voxel_size.csv')


def wtd_voxel_size():
    # Target: Livox
    print("Blickfeld Livox")
    evaluate_voxel_size(blickfeld_wtd, livox_wtd, evaluation_result_path + 'wtd_blickfeld_livox_voxel_size.csv')
    print("Cepton Livox")
    evaluate_voxel_size(cepton_wtd, livox_wtd, evaluation_result_path + 'wtd_cepton_livox_voxel_size.csv')

    # Target: Cepton
    print("Blickfeld Cepton")
    evaluate_voxel_size(blickfeld_wtd, cepton_wtd, evaluation_result_path + 'wtd_blickfeld_cepton_voxel_size.csv')
    print("Livox Cepton")
    evaluate_voxel_size(livox_wtd, cepton_wtd, evaluation_result_path + 'wtd_livox_cepton_voxel_size.csv')

    # Target: Blickfeld
    print("Cepton Blickfeld")
    evaluate_voxel_size(cepton_wtd, blickfeld_wtd, evaluation_result_path + 'wtd_cepton_blickfeld_voxel_size.csv')
    print("Livox Blickfeld")
    evaluate_voxel_size(livox_wtd, blickfeld_wtd, evaluation_result_path + 'wtd_livox_blickfeld_voxel_size.csv')

def multi_run(runs):
    # Target: Livox
    print("Blickfeld Livox")
    multi_run_evaluation(blickfeld_wtd, livox_wtd, runs, evaluation_result_path + 'wtd_blickfeld_livox_voxel_size.csv')
    print("Cepton Livox")
    multi_run_evaluation(cepton_wtd, livox_wtd, runs, evaluation_result_path + 'wtd_cepton_livox_voxel_size.csv')

    # Target: Cepton
    print("Blickfeld Cepton")
    multi_run_evaluation(blickfeld_wtd, cepton_wtd, runs, evaluation_result_path + 'wtd_blickfeld_cepton_voxel_size.csv')
    print("Livox Cepton")
    multi_run_evaluation(livox_wtd, cepton_wtd, runs, evaluation_result_path + 'wtd_livox_cepton_voxel_size.csv')

    # Target: Blickfeld
    print("Cepton Blickfeld")
    multi_run_evaluation(cepton_wtd, blickfeld_wtd, runs, evaluation_result_path + 'wtd_cepton_blickfeld_voxel_size.csv')
    print("Livox Blickfeld")
    multi_run_evaluation(livox_wtd, blickfeld_wtd, runs, evaluation_result_path + 'wtd_livox_blickfeld_voxel_size.csv')

#multi_run(32)
wtd_voxel_size()