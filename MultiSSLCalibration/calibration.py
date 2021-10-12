import preprocessing as pp
import registration as reg


def calibrate(source, target, voxel_size):
    source_down = pp.down_sampling(source, voxel_size)
    target_down = pp.down_sampling(target, voxel_size)

    source_fpfh = reg.compute_fpfh(source_down, voxel_size)
    target_fpfh = reg.compute_fpfh(target_down, voxel_size)

    extrinsic_parameters = reg.fast_global_registration(
        source_down, target_down, source_fpfh, target_fpfh, voxel_size)

    return extrinsic_parameters
