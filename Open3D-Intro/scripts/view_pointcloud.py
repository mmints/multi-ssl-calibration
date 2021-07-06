import open3d as o3d

blickfeld = o3d.io.read_point_cloud("blickfeld.xyz")
blickfeld.paint_uniform_color([1, 0, 0])

cepton = o3d.io.read_point_cloud("cepton.xyz")
cepton.paint_uniform_color([0, 1, 0])

livox = o3d.io.read_point_cloud("livox.xyz")
livox.paint_uniform_color([0, 0, 1])

xeno = o3d.io.read_point_cloud("xeno.xyz")
xeno.paint_uniform_color([1, 1, 0])


o3d.visualization.draw_geometries([blickfeld, cepton, livox, xeno],
                                  zoom=0.3412,
                                  front=[0.4257, -0.2125, -0.8795],
                                  lookat=[2.6172, 2.0475, 1.532],
                                  up=[-0.0694, -0.9768, 0.2024])

