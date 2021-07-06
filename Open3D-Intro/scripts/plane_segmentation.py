import open3d as o3d

pcd = o3d.io.read_point_cloud("blickfeld.xyz")

plane_model, inliers = pcd.segment_plane(distance_threshold=0.1,
                                         ransac_n=20,
                                         num_iterations=1000)
[a, b, c, d] = plane_model
print(f"Plane equation: {a:.2f}x + {b:.2f}y + {c:.2f}z + {d:.2f} = 0")

inlier_cloud = pcd.select_by_index(inliers)
inlier_cloud.paint_uniform_color([1.0, 0, 0])
outlier_cloud = pcd.select_by_index(inliers, invert=True)

outlier_cloud.paint_uniform_color([0.8, 0.8, 0.8]) 

o3d.visualization.draw_geometries([inlier_cloud, outlier_cloud],
                                    zoom=0.08,
                                    front=[ -0.99917470183884072, -0.010041133219493062, 0.039358491446346885 ],
                                    lookat=[ 33.482899389678508, 2.7647366266309228, 0.67887876391042501 ],
                                    up=[ 0.040023814084511403, -0.078090153573524862, 0.996142571232146 ])