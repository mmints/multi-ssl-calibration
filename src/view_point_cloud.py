#!/usr/bin/env python3

import sys
import open3d as o3d

if len(sys.argv) < 2:
    print("None or Wrong input!")
    print("First argument: Path to point cloud file")
    print("It is possible to visualize multiple point clouds")


file_names = sys.argv
file_names.remove(sys.argv[0])

point_clouds = []

for file in file_names:
    pcl = o3d.io.read_point_cloud(file)
    point_clouds.append(pcl)
    print("File '" + file + "' was loaded.")

print(str(len(point_clouds)) + " point clouds were loaded.")

o3d.visualization.draw_geometries(point_clouds,
                                  zoom=0.2,
                                  front=[ -0.92151286381232789, 0.26427218558510746, 0.28455975427750257 ],
                                  lookat=[ 8.4574820035411662, -2.2114436625412188, -1.4889007439918474 ],
                                  up=[ 0.27356011375049832, -0.078352576710866553, 0.95865830090162163 ])