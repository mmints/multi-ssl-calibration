#!/usr/bin/env python3

import open3d as o3d
import calibration as calib
import visualisation as vis

if __name__ == "__main__":
    blickfeld_source = o3d.io.read_point_cloud("../data_xyz/blickfeld-0.xyz")
    cepton_source = o3d.io.read_point_cloud("../data_xyz/cepton-0.xyz")
    #xeno_source = o3d.io.read_point_cloud("../data_xyz/xeno-0.xyz")

    target_1 = o3d.io.read_point_cloud("../data_xyz/livoxMiddle-0.xyz")
    target_2 = o3d.io.read_point_cloud("../data_xyz/livoxLeft-0.xyz")
    target_3 = o3d.io.read_point_cloud("../data_xyz/livoxRight-2.xyz")
    target = target_1 + target_2 + target_3

    blickfeld_source.paint_uniform_color([1.0, 0.0, 0.0])
    cepton_source.paint_uniform_color([0.0, 0.0, 1.0])
    #xeno_source.paint_uniform_color([0.0, 1.0, 1.0])
    target.paint_uniform_color([0.0, 1.0, 0.0])

    vertex_size = 0.5

    blickfeld_extr_param, blickfeld_error_before, blickfeld_error_after = calib.calibrate(blickfeld_source, target, vertex_size)
    cepton_extr_param, cepton_error_before, cepton_error_after = calib.calibrate(cepton_source, target, vertex_size)
    #xeno_extr_param, xeno_error_before, xeno_error_after = calib.calibrate(xeno_source, target, vertex_size)

    print("[1]-- BLICKFELD -- RMSE - Before: " + str(blickfeld_error_before) +  " - After: " + str(blickfeld_error_after))
    print("[1]-- CEPTON -- RMSE - Before: " + str(cepton_error_before) +  " - After: " + str(cepton_error_after))
    #print("-- XENO -- RMSE - Before: " + str(xeno_error_before) +  " - After: " + str(xeno_error_after))

    print("-----")

    blickfeld_source.transform(blickfeld_extr_param)
    cepton_source.transform(cepton_extr_param)

    blickfeld_extr_param, blickfeld_error_before, blickfeld_error_after = calib.calibrate(blickfeld_source, target, vertex_size)
    cepton_extr_param, cepton_error_before, cepton_error_after = calib.calibrate(cepton_source, target, vertex_size)
    #xeno_extr_param, xeno_error_before, xeno_error_after = calib.calibrate(xeno_source, target, vertex_size)

    print("[2]-- BLICKFELD -- RMSE - Before: " + str(blickfeld_error_before) +  " - After: " + str(blickfeld_error_after))
    print("[2]-- CEPTON -- RMSE - Before: " + str(cepton_error_before) +  " - After: " + str(cepton_error_after))
    #print("-- XENO -- RMSE - Before: " + str(xeno_error_before) +  " - After: " + str(xeno_error_after))

    print("-----")

    blickfeld_source.transform(blickfeld_extr_param)
    cepton_source.transform(cepton_extr_param)

    blickfeld_extr_param, blickfeld_error_before, blickfeld_error_after = calib.calibrate(blickfeld_source, target, vertex_size)
    cepton_extr_param, cepton_error_before, cepton_error_after = calib.calibrate(cepton_source, target, vertex_size)
    #xeno_extr_param, xeno_error_before, xeno_error_after = calib.calibrate(xeno_source, target, vertex_size)

    print("[3]-- BLICKFELD -- RMSE - Before: " + str(blickfeld_error_before) +  " - After: " + str(blickfeld_error_after))
    print("[3]-- CEPTON -- RMSE - Before: " + str(cepton_error_before) +  " - After: " + str(cepton_error_after))
    #print("-- XENO -- RMSE - Before: " + str(xeno_error_before) +  " - After: " + str(xeno_error_after))

    print("-----")

    blickfeld_source.transform(blickfeld_extr_param)
    cepton_source.transform(cepton_extr_param)

    blickfeld_extr_param, blickfeld_error_before, blickfeld_error_after = calib.calibrate(blickfeld_source, target, vertex_size)
    cepton_extr_param, cepton_error_before, cepton_error_after = calib.calibrate(cepton_source, target, vertex_size)
    #xeno_extr_param, xeno_error_before, xeno_error_after = calib.calibrate(xeno_source, target, vertex_size)

    print("[4]-- BLICKFELD -- RMSE - Before: " + str(blickfeld_error_before) +  " - After: " + str(blickfeld_error_after))
    print("[4]-- CEPTON -- RMSE - Before: " + str(cepton_error_before) +  " - After: " + str(cepton_error_after))
    #print("-- XENO -- RMSE - Before: " + str(xeno_error_before) +  " - After: " + str(xeno_error_after))

    print("-----")

    blickfeld_source.transform(blickfeld_extr_param)
    cepton_source.transform(cepton_extr_param)

    blickfeld_extr_param, blickfeld_error_before, blickfeld_error_after = calib.calibrate(blickfeld_source, target, vertex_size)
    cepton_extr_param, cepton_error_before, cepton_error_after = calib.calibrate(cepton_source, target, vertex_size)
    #xeno_extr_param, xeno_error_before, xeno_error_after = calib.calibrate(xeno_source, target, vertex_size)

    print("[5]-- BLICKFELD -- RMSE - Before: " + str(blickfeld_error_before) +  " - After: " + str(blickfeld_error_after))
    print("[5]-- CEPTON -- RMSE - Before: " + str(cepton_error_before) +  " - After: " + str(cepton_error_after))
    #print("-- XENO -- RMSE - Before: " + str(xeno_error_before) +  " - After: " + str(xeno_error_after))

    print("-----")

    blickfeld_source.transform(blickfeld_extr_param)
    cepton_source.transform(cepton_extr_param)

    blickfeld_extr_param, blickfeld_error_before, blickfeld_error_after = calib.calibrate(blickfeld_source, target, vertex_size)
    cepton_extr_param, cepton_error_before, cepton_error_after = calib.calibrate(cepton_source, target, vertex_size)
    #xeno_extr_param, xeno_error_before, xeno_error_after = calib.calibrate(xeno_source, target, vertex_size)

    print("[6]-- BLICKFELD -- RMSE - Before: " + str(blickfeld_error_before) +  " - After: " + str(blickfeld_error_after))
    print("[6]-- CEPTON -- RMSE - Before: " + str(cepton_error_before) +  " - After: " + str(cepton_error_after))
    #print("-- XENO -- RMSE - Before: " + str(xeno_error_before) +  " - After: " + str(xeno_error_after))

    print("-----")

    blickfeld_source.transform(blickfeld_extr_param)
    cepton_source.transform(cepton_extr_param)

    blickfeld_extr_param, blickfeld_error_before, blickfeld_error_after = calib.calibrate(blickfeld_source, target, vertex_size)
    cepton_extr_param, cepton_error_before, cepton_error_after = calib.calibrate(cepton_source, target, vertex_size)
    #xeno_extr_param, xeno_error_before, xeno_error_after = calib.calibrate(xeno_source, target, vertex_size)

    print("[7]-- BLICKFELD -- RMSE - Before: " + str(blickfeld_error_before) +  " - After: " + str(blickfeld_error_after))
    print("[7]-- CEPTON -- RMSE - Before: " + str(cepton_error_before) +  " - After: " + str(cepton_error_after))
    #print("-- XENO -- RMSE - Before: " + str(xeno_error_before) +  " - After: " + str(xeno_error_after))


    #vis.draw([blickfeld_source, cepton_source, xeno_source, target])
    vis.draw([blickfeld_source, cepton_source, target])
    
    blickfeld_source.transform(blickfeld_extr_param)
    cepton_source.transform(cepton_extr_param)
    #xeno_source.transform(xeno_extr_param)

    #vis.draw([blickfeld_source, cepton_source, xeno_source, target])
    vis.draw([blickfeld_source, cepton_source, target])
