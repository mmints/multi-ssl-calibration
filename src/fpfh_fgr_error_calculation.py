#!/usr/bin/env python3

import open3d as o3d
import numpy as np
import copy

def preprocess_point_cloud(pcd, voxel_size):
    cl, ind = pcd.remove_statistical_outlier(nb_neighbors=200, std_ratio=2.)
    pcd_outlier = pcd.select_by_index(ind)

    pcd_down = pcd_outlier.voxel_down_sample(voxel_size)

    radius_normal = voxel_size * 2
    pcd_down.estimate_normals(
        o3d.geometry.KDTreeSearchParamHybrid(radius=radius_normal, max_nn=30))

    radius_feature = voxel_size * 5
    pcd_fpfh = o3d.pipelines.registration.compute_fpfh_feature(
        pcd_down,
        o3d.geometry.KDTreeSearchParamHybrid(radius=radius_feature, max_nn=100))
    return pcd_down, pcd_fpfh

def get_feature_indices(feature_data, bin, threshold):
    feature_list = np.argwhere(feature_data[bin] > threshold[bin])
    feature_list = feature_list.flatten().tolist()
    return feature_list

def fast_global_registration(source_down, target_down, source_fpfh,
                                     target_fpfh, voxel_size):
    distance_threshold = voxel_size * 0.3
#    print(":: Apply fast global registration with distance threshold %.3f" \
#            % distance_threshold)
    result = o3d.pipelines.registration.registration_fast_based_on_feature_matching(
        source_down, target_down, source_fpfh, target_fpfh,
        o3d.pipelines.registration.FastGlobalRegistrationOption(
            maximum_correspondence_distance=distance_threshold))
    return result

def draw(pcd_list):
    o3d.visualization.draw_geometries(pcd_list,
                                    zoom=0.02,
                                    front=[-0.88207343240636815, 0.23772630073755963, 0.40673414631732574],
                                    lookat=[11.940487878864165, -0.58109376005067859, -1.6723159874529427],
                                    up=[0.43057972625745072, 0.056464467922324971, 0.90078458201631517])

def get_intersecting_point_clouds(pcd_1, pcd_2):
    pcd_1_bb = pcd_1.get_oriented_bounding_box()
    pcd_2_bb = pcd_2.get_oriented_bounding_box()

    pcd_1_cropped = pcd_1.crop(pcd_2_bb)
    pcd_2_cropped = pcd_2.crop(pcd_1_bb)

    return pcd_1_cropped, pcd_2_cropped

# Example Point Clouds of Cepton and Livox

source = o3d.io.read_point_cloud("../data_xyz/blickfeld-0.xyz")
#source = o3d.io.read_point_cloud("../data_xyz/cepton-0.xyz")

# Livox
target_1 = o3d.io.read_point_cloud("../data_xyz/livoxMiddle-0.xyz")
target_2 = o3d.io.read_point_cloud("../data_xyz/livoxLeft-0.xyz") 
target_3 = o3d.io.read_point_cloud("../data_xyz/livoxRight-2.xyz")

# concatenate all three livox sensors 
target = target_1 + target_2 + target_3

# Colorize
source.paint_uniform_color([1.0, 0.0, 0.0])
target.paint_uniform_color([0.0, 1.0, 0.0])

# Downsample Point Clouds and calculate FPFH
voxel_size = 0.3 
source_down, source_fpfh_down = preprocess_point_cloud(source, voxel_size)
target_down, target_fpfh_down = preprocess_point_cloud(target, voxel_size)

radius_normal = voxel_size * 2
radius_feature = voxel_size * 5

source.estimate_normals(o3d.geometry.KDTreeSearchParamHybrid(radius=radius_normal, max_nn=30))
target.estimate_normals(o3d.geometry.KDTreeSearchParamHybrid(radius=radius_normal, max_nn=30))

source_fpfh = o3d.pipelines.registration.compute_fpfh_feature( source, o3d.geometry.KDTreeSearchParamHybrid(radius=radius_feature, max_nn=100))
target_fpfh = o3d.pipelines.registration.compute_fpfh_feature( target, o3d.geometry.KDTreeSearchParamHybrid(radius=radius_feature, max_nn=100))

print(source_fpfh)
print(target_fpfh)

source_feature_median = np.median(source_fpfh.data, axis=1)
target_feature_median = np.median(target_fpfh.data, axis=1)

source_edge_feature_idx = get_feature_indices(source_fpfh.data, 12, source_feature_median)
source_plane_feature_idx = get_feature_indices(source_fpfh.data, 16, source_feature_median)

target_edge_feature_idx = get_feature_indices(target_fpfh.data, 12, target_feature_median)
target_plane_feature_idx = get_feature_indices(target_fpfh.data, 16, target_feature_median)

source_edge_pcd = source.select_by_index(source_edge_feature_idx)
source_plane_pcd = source.select_by_index(source_plane_feature_idx)

target_edge_pcd = target.select_by_index(target_edge_feature_idx)
target_plane_pcd = target.select_by_index(target_plane_feature_idx)

source_edge_pcd.paint_uniform_color([1.0, 0.0, 0.0])
source_plane_pcd.paint_uniform_color([1.0, 0.0, 0.0])

target_edge_pcd.paint_uniform_color([0.0, 1.0, 0.0])
target_plane_pcd.paint_uniform_color([0.0, 1.0, 0.0])

#draw([target_plane_pcd, target_edge_pcd, source_plane_pcd, source_edge_pcd])

result_fast = fast_global_registration(source_down, target_down, source_fpfh_down, target_fpfh_down, voxel_size)

trans_metric = np.asarray([[1.0, 0.0, 0.0, 0.0],
                           [0.0, 1.0, 0.0, 0.0],
                           [0.0, 0.0, 1.0, 0.0],
                           [0.0, 0.0, 0.0, 1.0]])
                           
draw([target_edge_pcd, source_edge_pcd])

target_intersec, source_intersec = get_intersecting_point_clouds(target_edge_pcd, source_edge_pcd)

draw([target_intersec, source_intersec])


evaluation_result = o3d.pipelines.registration.evaluate_registration(target_intersec, source_intersec, 1.0, trans_metric)
print("RMSE Before: " + str(evaluation_result.inlier_rmse))

source_plane_pcd = source_plane_pcd.transform(result_fast.transformation)
source_edge_pcd = source_edge_pcd.transform(result_fast.transformation)

draw([target_edge_pcd, source_edge_pcd])

print("RMSE in FGR Function: " + str(result_fast.inlier_rmse))

source_trans = source.transform(result_fast.transformation)
draw([source_trans, target])
