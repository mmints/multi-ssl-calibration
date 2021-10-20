import preprocessing as pp
import registration as reg
import error_calculation as errc
import visualisation as vis


def calibrate(source_in, target_in, voxel_size):

    source = pp.remove_outlier(source_in)
    target = pp.remove_outlier(target_in)

    # Call multiple time for a better intersection calculation
    # TODO: Evaluate how often this should be done.
    source, target = pp.get_intersecting_point_clouds(source, target)
    source, target = pp.get_intersecting_point_clouds(source, target)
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

    return extrinsic_parameters, error_before, error_after
