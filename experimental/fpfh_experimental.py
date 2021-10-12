#!/usr/bin/env python3

import open3d as o3d
import numpy as np
import copy

def draw(source, feature):
    o3d.visualization.draw_geometries([source, feature],
                                    zoom=0.02,
                                    front=[-0.88207343240636815, 0.23772630073755963, 0.40673414631732574],
                                    lookat=[11.940487878864165, -0.58109376005067859, -1.6723159874529427],
                                    up=[0.43057972625745072, 0.056464467922324971, 0.90078458201631517])

source = o3d.io.read_point_cloud("../data_xyz/cepton-0.xyz")
cl, ind = source.remove_statistical_outlier(nb_neighbors=200, std_ratio=2.)
source = source.select_by_index(ind)
source.paint_uniform_color([0, 0.651, 0.929])

voxel_size = 0.3

radius_normal = voxel_size * 2
source.estimate_normals(o3d.geometry.KDTreeSearchParamHybrid(radius=radius_normal, max_nn=30))

radius_feature = voxel_size * 5
pcd_fpfh = o3d.pipelines.registration.compute_fpfh_feature( source, o3d.geometry.KDTreeSearchParamHybrid(radius=radius_feature, max_nn=100))

print(pcd_fpfh)

fpfh_transposed = np.transpose(pcd_fpfh.data)

fpfh_feature_mean = np.mean(pcd_fpfh.data, axis=1)
fpfh_feature_median = np.median(pcd_fpfh.data, axis=1)

index = 16
feature_16 = np.argwhere(pcd_fpfh.data[index] >= fpfh_feature_median[index])
feature_16 = feature_16.flatten()
feature_16 = feature_16.tolist()
#print(feature_16)

feature_16_pcl = source.select_by_index(feature_16)
feature_16_pcl.paint_uniform_color([1.0, 0.0, 0.0])

draw(source, feature_16_pcl)

#import matplotlib.pyplot as plt
#plt.plot(fpfh_feature_means, 'b+')
#plt.plot(fpfh_feature_medians, 'r+')

#plt.show()