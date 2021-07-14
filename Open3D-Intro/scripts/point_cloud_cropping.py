#!/usr/bin/env python3

import open3d as o3d

pcl_1 = o3d.io.read_point_cloud("../../data_xyz/cepton-0.xyz")
pcl_1.paint_uniform_color([1, 0, 0])

plc_center = pcl_1.get_center()
print("PCL Center: " + str(plc_center))

cube = o3d.geometry.TriangleMesh.create_box(2.5, 2.5, 2.5)
cube.paint_uniform_color([1, 1, 0])
print("Cube Center on Create: " + str(cube.get_center()))
# The origin of the box is set at one the lower corners

print("Translate Cube into World Center")
cube.translate([-1.25, -1.25, -1.25])
print("Cube Center: " + str(cube.get_center()))

print("Translate Cube into the center of the PCL")
cube.translate(plc_center)

print("Translate Cube to fit the Cropping Area.")
cube.translate([0.3, -0.25, -0.6])   # TODO: Make this interactive

bounding_box = cube.get_axis_aligned_bounding_box()

print("Cube Center: " + str(cube.get_center()))

pcl_cropped = pcl_1.crop(bounding_box)
pcl_cropped.paint_uniform_color([0, 1, 0])

o3d.visualization.draw_geometries([pcl_1, bounding_box, pcl_cropped])

print("Save cropped point cloud")
o3d.io.write_point_cloud("cepton_cropped.xyz", pcl_cropped)
