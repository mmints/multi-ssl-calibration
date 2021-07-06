import open3d as o3d

blickfeld = o3d.io.read_point_cloud("blickfeld.xyz")

print("Recompute the normal of the downsampled point cloud")
blickfeld.estimate_normals(
    search_param=o3d.geometry.KDTreeSearchParamHybrid(radius=0.1, max_nn=30))
o3d.visualization.draw_geometries([blickfeld],
                                    zoom=0.08,
                                    front=[ -0.99917470183884072, -0.010041133219493062, 0.039358491446346885 ],
                                    lookat=[ 33.482899389678508, 2.7647366266309228, 0.67887876391042501 ],
                                    up=[ 0.040023814084511403, -0.078090153573524862, 0.996142571232146 ],
                                    point_show_normal=True)

