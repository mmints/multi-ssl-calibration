#!/usr/bin/env python3

import open3d as o3d
import numpy as np
import copy

def remove_outlier(pcd):
    cl, ind = pcd.remove_statistical_outlier(nb_neighbors=200, std_ratio=2.)  
    return pcd.select_by_index(ind)

def draw(pcd_list):
    o3d.visualization.draw_geometries(pcd_list,
                                    zoom=0.02,
                                    front=[-0.88207343240636815, 0.23772630073755963, 0.40673414631732574],
                                    lookat=[11.940487878864165, -0.58109376005067859, -1.6723159874529427],
                                    up=[0.43057972625745072, 0.056464467922324971, 0.90078458201631517])

def get_intersecting_point_clouds(pcd_1, pcd_2):
    pcd_1_bb = pcd_1.get_oriented_bounding_box()
    pcd_2_bb = pcd_2.get_oriented_bounding_box()

    pcd_1_cropped = pcd_1.crop(pcd_2_bb)
    pcd_2_cropped = pcd_2.crop(pcd_1_bb)

    return pcd_1_cropped, pcd_2_cropped

red = [1.0, 0.0, 0.0]
green = [0.0, 1.0, 0.0]
blue = [0.0, 0.0, 1.0]

blickfeld_pcd = o3d.io.read_point_cloud("../data_xyz/blickfeld-0.xyz")
blickfeld_pcd = remove_outlier(blickfeld_pcd)
blickfeld_bb = blickfeld_pcd.get_oriented_bounding_box()
blickfeld_pcd.paint_uniform_color(red)
blickfeld_bb.color = red


cepton_pcd = o3d.io.read_point_cloud("../data_xyz/cepton-0.xyz")
cepton_pcd = remove_outlier(cepton_pcd)
cepton_pcd.paint_uniform_color(green)

# Livox
livox_mid_pcd = o3d.io.read_point_cloud("../data_xyz/livoxMiddle-0.xyz")
livox_left_pcd = o3d.io.read_point_cloud("../data_xyz/livoxLeft-0.xyz") 
livox_right_pcd = o3d.io.read_point_cloud("../data_xyz/livoxRight-2.xyz")

# concatenate all three livox sensors 
livox_pcd = livox_mid_pcd + livox_left_pcd + livox_right_pcd
livox_pcd = remove_outlier(livox_pcd)
livox_pcd.paint_uniform_color(blue)

cepton_cropped_against_livox, livox_cropped_against_cepton = get_intersecting_point_clouds(cepton_pcd, livox_pcd)
cepton_cropped_against_livox, livox_cropped_against_cepton = get_intersecting_point_clouds(cepton_cropped_against_livox, livox_cropped_against_cepton)
cepton_cropped_against_livox, livox_cropped_against_cepton = get_intersecting_point_clouds(cepton_cropped_against_livox, livox_cropped_against_cepton)
cepton_cropped_against_livox, livox_cropped_against_cepton = get_intersecting_point_clouds(cepton_cropped_against_livox, livox_cropped_against_cepton)
cepton_cropped_against_livox, livox_cropped_against_cepton = get_intersecting_point_clouds(cepton_cropped_against_livox, livox_cropped_against_cepton)
cepton_cropped_against_livox, livox_cropped_against_cepton = get_intersecting_point_clouds(cepton_cropped_against_livox, livox_cropped_against_cepton)
cepton_cropped_against_livox, livox_cropped_against_cepton = get_intersecting_point_clouds(cepton_cropped_against_livox, livox_cropped_against_cepton)
cepton_cropped_against_livox, livox_cropped_against_cepton = get_intersecting_point_clouds(cepton_cropped_against_livox, livox_cropped_against_cepton)



draw([cepton_pcd, livox_pcd])
draw([cepton_cropped_against_livox, livox_cropped_against_cepton])
