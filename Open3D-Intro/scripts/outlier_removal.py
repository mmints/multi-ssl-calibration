import open3d as o3d

# spc -> simple point cloud
blickfeld = o3d.io.read_point_cloud("blickfeld.xyz")

cl, ind = blickfeld.remove_statistical_outlier(nb_neighbors=200,
                                                    std_ratio=2.)

inlier_cloud = blickfeld.select_by_index(ind)
outlier_cloud = blickfeld.select_by_index(ind, invert=True)

outlier_cloud.paint_uniform_color([1, 0, 0])
inlier_cloud.paint_uniform_color([0, 1, 0])

o3d.visualization.draw_geometries([inlier_cloud, outlier_cloud],
                                      zoom=0.08,
                                      front=[ -0.99917470183884072, -0.010041133219493062, 0.039358491446346885 ],
                                      lookat=[ 33.482899389678508, 2.7647366266309228, 0.67887876391042501 ],
                                      up=[ 0.040023814084511403, -0.078090153573524862, 0.996142571232146 ])