#!/usr/bin/env python3

# This script is an prototype of the calibration pipeline.
# First, two incoming point clouds are cropped to a certain area.       FIXME: NO!
# Second, the selected area is used in a global registration process.   FIXME: NO!
# Third, the resulting transformation is applied to on of the input point clouds.
# The result would be two point clouds, that are lying on each other.
# The selected point cloud are hardcoded for now.

import open3d as o3d
import numpy as np
import copy


def crop_point_cloud(point_cloud):
    cropping_cube = o3d.geometry.TriangleMesh.create_box(2.5, 2.5, 2.5)
    cropping_cube.translate([-1.25, -1.25, -1.25])
    cropping_cube.translate(point_cloud.get_center())
    return point_cloud.crop(cropping_cube.get_axis_aligned_bounding_box())


def draw_registration_result(source, target, transformation):
    source_temp = copy.deepcopy(source)
    target_temp = copy.deepcopy(target)
    source_temp.paint_uniform_color([1, 0.706, 0])
    target_temp.paint_uniform_color([0, 0.651, 0.929])
    source_temp.transform(transformation)
    o3d.visualization.draw_geometries([source_temp, target_temp],
                                    zoom=0.02,
                                    front=[-0.88207343240636815, 0.23772630073755963, 0.40673414631732574],
                                    lookat=[11.940487878864165, -0.58109376005067859, -1.6723159874529427],
                                    up=[0.43057972625745072, 0.056464467922324971, 0.90078458201631517])


def preprocess_point_cloud(pcd, voxel_size):
    print(":: Remove statistical outlier.")
    cl, ind = pcd.remove_statistical_outlier(nb_neighbors=200, std_ratio=2.)
    pcd_outlier = pcd.select_by_index(ind)

    print(":: Downsample with a voxel size %.3f." % voxel_size)
    pcd_down = pcd_outlier.voxel_down_sample(voxel_size)

    radius_normal = voxel_size * 2
    print(":: Estimate normal with search radius %.3f." % radius_normal)
    pcd_down.estimate_normals(
        o3d.geometry.KDTreeSearchParamHybrid(radius=radius_normal, max_nn=30))

    radius_feature = voxel_size * 5
    print(":: Compute FPFH feature with search radius %.3f." % radius_feature)
    pcd_fpfh = o3d.pipelines.registration.compute_fpfh_feature(
        pcd_down,
        o3d.geometry.KDTreeSearchParamHybrid(radius=radius_feature, max_nn=100))
    return pcd_down, pcd_fpfh

def fast_global_registration(source_down, target_down, source_fpfh,
                                     target_fpfh, voxel_size):
    distance_threshold = voxel_size * 0.5
    print(":: Apply fast global registration with distance threshold %.3f" \
            % distance_threshold)
    result = o3d.pipelines.registration.registration_fast_based_on_feature_matching(
        source_down, target_down, source_fpfh, target_fpfh,
        o3d.pipelines.registration.FastGlobalRegistrationOption(
            maximum_correspondence_distance=distance_threshold))
    return result


source = o3d.io.read_point_cloud("../../data_xyz/cepton-0.xyz")
# source_cropped = crop_point_cloud(source)

target = o3d.io.read_point_cloud("../../data_xyz/blickfeld-0.xyz")
# target_cropped = crop_point_cloud(target)

voxel_size = 0.5

# FIXME: The cropped point cloud were never used in the calculation.
# FIXME: The FGR works better on the complete point cloud!
source_down, source_fpfh = preprocess_point_cloud(source, voxel_size)
target_down, target_fpfh = preprocess_point_cloud(target, voxel_size)

trans_init = np.identity(4)

result_fast = fast_global_registration(source_down, target_down, source_fpfh, target_fpfh, voxel_size)

print(result_fast)
print(result_fast.transformation)

# Before
draw_registration_result(source, target, trans_init)

# After
draw_registration_result(source, target, result_fast.transformation)

