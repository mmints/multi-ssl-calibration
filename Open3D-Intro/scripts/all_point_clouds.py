import open3d as o3d

blickfeld = o3d.io.read_point_cloud("../pointclouds/blickfeld.xyz")
blickfeld.paint_uniform_color([1, 0, 0])
cl, ind = blickfeld.remove_statistical_outlier(nb_neighbors=200, std_ratio=2.)
blickfeld = blickfeld.select_by_index(ind)

cepton = o3d.io.read_point_cloud("../pointclouds/cepton.xyz")
cepton.paint_uniform_color([0, 1, 0])
cl, ind = cepton.remove_statistical_outlier(nb_neighbors=200, std_ratio=2.)
cepton = cepton.select_by_index(ind)

livox = o3d.io.read_point_cloud("../pointclouds/livox.xyz")
livox.paint_uniform_color([0, 0, 1])
cl, ind = livox.remove_statistical_outlier(nb_neighbors=200, std_ratio=2.)
livox = livox.select_by_index(ind)

xeno = o3d.io.read_point_cloud("../pointclouds/xeno.xyz")
xeno.paint_uniform_color([1, 1, 0])
cl, ind = xeno.remove_statistical_outlier(nb_neighbors=200, std_ratio=2.)
xeno = xeno.select_by_index(ind)

o3d.visualization.draw_geometries([blickfeld, cepton, livox, xeno],
                                  zoom=0.2,
                                  front=[ -0.92151286381232789, 0.26427218558510746, 0.28455975427750257 ],
                                  lookat=[ 8.4574820035411662, -2.2114436625412188, -1.4889007439918474 ],
                                  up=[ 0.27356011375049832, -0.078352576710866553, 0.95865830090162163 ])