#!/usr/bin/env python3

# Presents two given point clouds, visualized in red and green.

import sys
import open3d as o3d

pcl_1 = o3d.io.read_point_cloud(sys.argv[1])
pcl_1.paint_uniform_color([1, 0, 0])

pcl_2 = o3d.io.read_point_cloud(sys.argv[2])
pcl_2.paint_uniform_color([0, 1, 0])

pcl_3 = o3d.io.read_point_cloud(sys.argv[3])
pcl_3.paint_uniform_color([0, 0, 1])

o3d.visualization.draw_geometries([pcl_1, pcl_2, pcl_3],
                                  zoom=0.2,
                                  front=[ -0.92151286381232789, 0.26427218558510746, 0.28455975427750257 ],
                                  lookat=[ 8.4574820035411662, -2.2114436625412188, -1.4889007439918474 ],
                                  up=[ 0.27356011375049832, -0.078352576710866553, 0.95865830090162163 ])