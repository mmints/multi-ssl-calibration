import numpy as np

import threading
from concurrent.futures import ThreadPoolExecutor, as_completed
from dataclasses import dataclass

import preprocessing as pp
import registration as reg
import error_calculation as errc


@dataclass
class CalibrationResults:
    extrinsic_parameters: np.ndarray
    error_before: float
    error_after: float


def calibrate(source_in, target_in, voxel_size, intersect_depth=1):

    source = pp.remove_outlier(source_in)
    target = pp.remove_outlier(target_in)

    # Call multiple time for a better intersection calculation
    # TODO: Evaluate how often this should be done.
    for i in range(intersect_depth):
        source, target = pp.get_intersecting_point_clouds(source, target)

    # Calculate Error only on intersection area but on full resolution
    error_before = errc.calculate_rmse(source, target)

    source_down = pp.down_sampling(source, voxel_size)
    target_down = pp.down_sampling(target, voxel_size)

    source_fpfh = reg.compute_fpfh(source_down, voxel_size)
    target_fpfh = reg.compute_fpfh(target_down, voxel_size)

    extrinsic_parameters = reg.fast_global_registration(
        source_down, target_down, source_fpfh, target_fpfh, voxel_size)

    # Calculate Error only on intersection area but on full resolution
    error_after = errc.calculate_rmse(source, target, extrinsic_parameters)

    return CalibrationResults(extrinsic_parameters, error_before, error_after)

def calibrate_no_voxilization(source_in, target_in, intersect_depth=1):

    source = pp.remove_outlier(source_in)
    target = pp.remove_outlier(target_in)

    # Call multiple time for a better intersection calculation
    # TODO: Evaluate how often this should be done.
    for i in range(intersect_depth):
        source, target = pp.get_intersecting_point_clouds(source, target)

    # Calculate Error only on intersection area but on full resolution
    error_before = errc.calculate_rmse(source, target)

    source_fpfh = reg.compute_fpfh(source_in, 0.0)
    target_fpfh = reg.compute_fpfh(target_in, 0.0)

    extrinsic_parameters = reg.fast_global_registration(
        source_in, target_in, source_fpfh, target_fpfh, 0.0)

    # Calculate Error only on intersection area but on full resolution
    error_after = errc.calculate_rmse(source, target, extrinsic_parameters)

    return CalibrationResults(extrinsic_parameters, error_before, error_after)


# Experimental Multi Threaded Implementation: FIXME: This is not faster then sequential execution
def multi_threaded_calibration(sources_in, target_in, voxel_size, intersect_depth=3):
    with ThreadPoolExecutor() as executor:
        futures = [executor.submit(calibrate, source_in, target_in, voxel_size, intersect_depth) for source_in in sources_in]

    result = []

    for future in as_completed(futures):
        result.append(future.result())

    return result
