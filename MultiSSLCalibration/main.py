#!/usr/bin/env python3

import time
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

    vis.draw([blickfeld_source, cepton_source, target])

    vertex_size = 0.5

    print("TEST MULTI THREADING!")

    start_time = time.time()
    print(type(start_time))
    result = calib.multi_threaded_calibration([blickfeld_source, cepton_source], target, vertex_size)
    print("--- %s seconds ---" % (time.time() - start_time))

    print(result)

    print("END MULTI THREADING")

    start_time = time.time()
    blickfeld_result = calib.calibrate(blickfeld_source, target, vertex_size)
    cepton_result = calib.calibrate(cepton_source, target, vertex_size)
    print("--- %s seconds ---" % (time.time() - start_time))

    #xeno_result = calib.calibrate(xeno_source, target, vertex_size)

    print("[1]-- BLICKFELD -- RMSE - Before: " + str(blickfeld_result.error_before) +  " - After: " + str(blickfeld_result.error_after))
    print("[1]-- CEPTON -- RMSE - Before: " + str(cepton_result.error_before) +  " - After: " + str(cepton_result.error_after))
    #print("-- XENO -- RMSE - Before: " + str(xeno_error_before) +  " - After: " + str(xeno_error_after))

    blickfeld_source.transform(blickfeld_result.extrinsic_parameters)
    cepton_source.transform(cepton_result.extrinsic_parameters)
    #xeno_source.transform(xeno_extr_param)

    #vis.draw([blickfeld_source, cepton_source, xeno_source, target])
    vis.draw([blickfeld_source, cepton_source, target])
