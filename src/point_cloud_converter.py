#!/usr/bin/env python3

import sys
import open3d as o3d
import pandas as pd
import glob

if len(sys.argv) != 3:
    print("None or Wrong input!")
    print("First argument: Input Path")
    print("Second argument: Output Path")

in_path = sys.argv[1]
out_path = sys.argv[2]

all_files = glob.glob(in_path + "*.csv")

print("Getting data from: " + in_path)

b_counter = 0
c_counter = 0
x_counter = 0

ll_counter = 0
lm_counter = 0
lr_counter = 0

for filename in all_files:
    print("CURRENT FILE: " + filename)
    file = pd.read_csv(filename,header=[1], skiprows=[2])
    keep_col = ['x', 'y', 'z']

    file = file[keep_col]
    file = file[(file != 0).all(1)] # remove zeros

    if "Blickfeld" in filename:
        file.to_csv(out_path + "blickfeld-" + str(b_counter) + ".xyz", sep=' ', header=False, index=False)
        print("WRITE FILE TO: " + out_path + "blickfeld-" + str(b_counter) + ".xyz")
        b_counter += 1

    if "Cepton" in filename:
        file.to_csv(out_path + "cepton-" + str(c_counter) + ".xyz", sep=' ', header=False, index=False)
        print("WRITE FILE TO: " + out_path + "blickfeld-" + str(c_counter) + ".xyz")
        c_counter += 1

    if "LivoxLidar-1LVDG1F0062EUR1" in filename:
        file.to_csv(out_path + "livoxLeft-" + str(ll_counter) + ".xyz", sep=' ', header=False, index=False)
        print("WRITE FILE TO: " + out_path + "livoxLeft-" + str(ll_counter) + ".xyz")
        ll_counter += 1

    if "LivoxLidar-1LVDG1F0062EUR2" in filename:
        file.to_csv(out_path + "livoxMiddle-" + str(lm_counter) + ".xyz", sep=' ', header=False, index=False)
        print("WRITE FILE TO: " + out_path + "livoxMiddle-" + str(lm_counter) + ".xyz")
        lm_counter += 1

    if "LivoxLidar-1LVDG1F0062EUR3" in filename:
        file.to_csv(out_path + "livoxRight-" + str(lm_counter) + ".xyz", sep=' ', header=False, index=False)
        print("WRITE FILE TO: " + out_path + "livoxRight-" + str(lr_counter) + ".xyz")
        lr_counter += 1

    if "Xeno" in filename:
        file.to_csv(out_path + "xeno-" + str(x_counter) + ".xyz", sep=' ', header=False, index=False)
        print("WRITE FILE TO: " + out_path + "xeno-" + str(x_counter) + ".xyz")
        x_counter += 1

print("DONE!")