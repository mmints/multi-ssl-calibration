#!/usr/bin/env python3

# This script is an prototype of a calibration pipeline based on fast global registration.
# The result would be a transformation matrix that can be applied on one out of two point clouds.
# The FGR calculation can be repeated multiple times. The resulting matrices are then combined by mean.

# TODO: The selected point cloud are hardcoded for now.


import open3d as o3d
import numpy as np
import copy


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
#    print(":: Remove statistical outlier.")
    cl, ind = pcd.remove_statistical_outlier(nb_neighbors=200, std_ratio=2.)
    pcd_outlier = pcd.select_by_index(ind)

#    print(":: Downsample with a voxel size %.3f." % voxel_size)
    pcd_down = pcd_outlier.voxel_down_sample(voxel_size)

    radius_normal = voxel_size * 2
#    print(":: Estimate normal with search radius %.3f." % radius_normal)
    pcd_down.estimate_normals(
        o3d.geometry.KDTreeSearchParamHybrid(radius=radius_normal, max_nn=30))

    radius_feature = voxel_size * 5
#    print(":: Compute FPFH feature with search radius %.3f." % radius_feature)
    pcd_fpfh = o3d.pipelines.registration.compute_fpfh_feature(
        pcd_down,
        o3d.geometry.KDTreeSearchParamHybrid(radius=radius_feature, max_nn=100))
    return pcd_down, pcd_fpfh

def fast_global_registration(source_down, target_down, source_fpfh,
                                     target_fpfh, voxel_size):
    distance_threshold = voxel_size * 0.5
#    print(":: Apply fast global registration with distance threshold %.3f" \
#            % distance_threshold)
    result = o3d.pipelines.registration.registration_fast_based_on_feature_matching(
        source_down, target_down, source_fpfh, target_fpfh,
        o3d.pipelines.registration.FastGlobalRegistrationOption(
            maximum_correspondence_distance=distance_threshold))
    return result


source = o3d.io.read_point_cloud("../data_xyz/cepton-0.xyz")
target_1 = o3d.io.read_point_cloud("../data_xyz/livoxMiddle-0.xyz")
target_2 = o3d.io.read_point_cloud("../data_xyz/livoxLeft-0.xyz") 
target_3 = o3d.io.read_point_cloud("../data_xyz/livoxRight-2.xyz")

# Experiment der Metrik!
trans_metric = np.asarray([[1.0, 0.0, 0.0, 0.0],
                           [0.0, 1.0, 0.0, 0.0],
                           [0.0, 0.0, 1.0, 0.0],
                           [0.0, 0.0, 0.0, 1.0]])

evaluation_result = o3d.pipelines.registration.evaluate_registration(source, target_1, 1.0, trans_metric)
print("RMSE Before: " + str(evaluation_result.inlier_rmse))

target = target_1 + target_2 + target_3 # .transform(trans_metric) #  + target_2 + target_3

voxel_size = 0.5

source_down, source_fpfh = preprocess_point_cloud(source, voxel_size)
target_down, target_fpfh = preprocess_point_cloud(target, voxel_size)

trans_init = np.identity(4)
# print(trans_init)
transformations = []
iteration_count = 10

# print(transformations)

for i in range(iteration_count):
    result_fast = fast_global_registration(source_down, target_down, source_fpfh, target_fpfh, voxel_size)
#    print(result_fast)
#    print(result_fast.transformation)
    transformations.append(result_fast.transformation)

# print(transformations)
final_trans = np.mean(np.array(transformations), axis=0)

# print(final_trans)

print("RMSE After: " + str(result_fast.inlier_rmse))

# Before
draw_registration_result(source, target, trans_init)


draw_registration_result(source_down, target_down, trans_init)

# After
draw_registration_result(source_down, target_down, final_trans)

draw_registration_result(source, target, final_trans)
