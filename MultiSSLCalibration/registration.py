import copy
import open3d as o3d
import preprocessing as pp


def compute_fpfh(pcd, voxel_size, max_nn=100):
    pcd_cp = copy.deepcopy(pcd)    # Use copy to avoid adding normals to point cloud
    pp.estimate_normals(pcd_cp)
    radius_feature = voxel_size * (10 * voxel_size)    # TODO: Same question as in normal estimation
    pcd_fpfh = o3d.pipelines.registration.compute_fpfh_feature(
        pcd_cp,
        o3d.geometry.KDTreeSearchParamHybrid(radius=radius_feature, max_nn=max_nn))
    return pcd_fpfh


def fast_global_registration(source_down, target_down, source_fpfh,
                             target_fpfh, voxel_size):
    distance_threshold = voxel_size * 0.5    # TODO: Same question as in normal estimation
    result = o3d.pipelines.registration.registration_fast_based_on_feature_matching(
        source_down, target_down, source_fpfh, target_fpfh,
        o3d.pipelines.registration.FastGlobalRegistrationOption(
            maximum_correspondence_distance=distance_threshold))
    return result.transformation
