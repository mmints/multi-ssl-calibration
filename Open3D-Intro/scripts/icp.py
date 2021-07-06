import open3d as o3d
import numpy as np
import copy

# Helper Functions from the Tutorial:
def draw_registration_result(source, target, transformation):
    source_temp = copy.deepcopy(source)

    source_temp.paint_uniform_color([1, 0, 0])
    
    source_temp.transform(transformation)
    o3d.visualization.draw_geometries([source_temp, source, target],
                                  zoom=0.2,
                                  front=[ -0.92151286381232789, 0.26427218558510746, 0.28455975427750257 ],
                                  lookat=[ 8.4574820035411662, -2.2114436625412188, -1.4889007439918474 ],
                                  up=[ 0.27356011375049832, -0.078352576710866553, 0.95865830090162163 ])

# spc -> simple point cloud
blickfeld = o3d.io.read_point_cloud("../pointclouds/blickfeld.xyz")
cepton = o3d.io.read_point_cloud("../pointclouds/cepton.xyz")


blickfeld.paint_uniform_color([1, 0.706, 0])     # yellow
cepton.paint_uniform_color([0, 0.651, 0.929])   # blue

# First Visualization

o3d.visualization.draw_geometries([blickfeld],
                                  zoom=0.2,
                                  front=[ -0.92151286381232789, 0.26427218558510746, 0.28455975427750257 ],
                                  lookat=[ 8.4574820035411662, -2.2114436625412188, -1.4889007439918474 ],
                                  up=[ 0.27356011375049832, -0.078352576710866553, 0.95865830090162163 ])

o3d.visualization.draw_geometries([blickfeld, cepton],
                                  zoom=0.2,
                                  front=[ -0.92151286381232789, 0.26427218558510746, 0.28455975427750257 ],
                                  lookat=[ 8.4574820035411662, -2.2114436625412188, -1.4889007439918474 ],
                                  up=[ 0.27356011375049832, -0.078352576710866553, 0.95865830090162163 ])

# Outliner Removal

cl, ind_b = blickfeld.remove_statistical_outlier(nb_neighbors=50, std_ratio=2.0)
cl, ind_c = cepton.remove_statistical_outlier(nb_neighbors=50, std_ratio=2.0)

outlier_b = blickfeld.select_by_index(ind_b, invert=True)
outlier_c = cepton.select_by_index(ind_c, invert=True)

# remove the outliner and only keep the inliner
blickfeld = blickfeld.select_by_index(ind_b)
cepton = cepton.select_by_index(ind_c)

outlier_b.paint_uniform_color([1, 0, 0])    # red
outlier_c.paint_uniform_color([0, 1, 0])    # green

o3d.visualization.draw_geometries([blickfeld, outlier_b, cepton, outlier_c],
                                  zoom=0.2,
                                  front=[ -0.92151286381232789, 0.26427218558510746, 0.28455975427750257 ],
                                  lookat=[ 8.4574820035411662, -2.2114436625412188, -1.4889007439918474 ],
                                  up=[ 0.27356011375049832, -0.078352576710866553, 0.95865830090162163 ])

# Point2Point ICP
print("Setup point-to-point ICP")

threshold = 0.2
trans_init = np.identity(4)

source = cepton
target = blickfeld

print("Initial alignment")
evaluation = o3d.pipelines.registration.evaluate_registration(
    source, target, threshold, trans_init)

# fitness, which measures the overlapping area (# of inlier correspondences / # of points in target). The higher the better.
# inlier_rmse, which measures the RMSE of all inlier correspondences. The lower the better.

print(evaluation)

print("Apply point-to-point ICP")
reg_p2p = o3d.pipelines.registration.registration_icp(
    source, target, threshold, trans_init,
    o3d.pipelines.registration.TransformationEstimationPointToPoint(),
    o3d.pipelines.registration.ICPConvergenceCriteria(max_iteration=2000))
print(reg_p2p)
print("Transformation is:")
print(reg_p2p.transformation)
draw_registration_result(source, target, reg_p2p.transformation)

# Point2Plane ICP
print("Setup point-to-plane ICP")

threshold = 0.02
trans_init = np.identity(4)

# estimate normals
blickfeld.estimate_normals(search_param=o3d.geometry.KDTreeSearchParamHybrid(radius=0.1, max_nn=30))
cepton.estimate_normals(search_param=o3d.geometry.KDTreeSearchParamHybrid(radius=0.1, max_nn=30))

source = cepton
target = blickfeld

print("Apply point-to-plane ICP")
reg_p2l = o3d.pipelines.registration.registration_icp(
    source, target, threshold, trans_init,
    o3d.pipelines.registration.TransformationEstimationPointToPlane(),
    o3d.pipelines.registration.ICPConvergenceCriteria(max_iteration=2000))
print(reg_p2l)
print("Transformation is:")
print(reg_p2l.transformation)
draw_registration_result(source, target, reg_p2l.transformation)