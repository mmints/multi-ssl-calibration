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

for filename in all_files:
    print("CURRENT FILE: " + filename)
    file = pd.read_csv(filename,header=[1], skiprows=[2])
    keep_col = ['x', 'y', 'z']

    file = file[keep_col]
    file = file[(file != 0).all(1)] # remove zeros

    filename = filename.replace(".csv", ".xyz")
    filename = filename.replace(in_path, out_path)

    file.to_csv(filename, sep=' ', header=False, index=False)
    print("WRITE FILE TO: " + out_path + filename)

print("DONE!")