#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import sys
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

    # read Data
    table = pd.read_csv(filename, header=1)

    x_B = table['x']
    y_B = table['y']
    z_B = table['z']
    I_B = table['intensity']

    if "Blickfeld" in filename:
        file = open(out_path + "blickfeld-" + str(b_counter) + ".pcd", 'w')
        print("WRITE FILE TO: " + out_path + "blickfeld-" + str(b_counter) + ".pcd")
        b_counter += 1

    if "Cepton" in filename:
        file = open(out_path + "cepton-" + str(c_counter) + ".pcd", 'w')
        print("WRITE FILE TO: " + out_path + "cepton-" + str(c_counter) + ".pcd")
        c_counter += 1

    if "LivoxLidar-1LVDG1F0062EUR1" in filename:
        file = open(out_path + "livoxLeft-" + str(ll_counter) + ".pcd", 'w')
        print("WRITE FILE TO: " + out_path + "livoxLeft-" + str(ll_counter) + ".pcd")
        ll_counter += 1

    if "LivoxLidar-1LVDG1F0062EUR2" in filename:
        file = open(out_path + "livoxMiddle-" + str(lm_counter) + ".pcd", 'w')
        print("WRITE FILE TO: " + out_path + "livoxMiddle-" + str(lm_counter) + ".pcd")
        lm_counter += 1

    if "LivoxLidar-1LVDG1F0062EUR3" in filename:
        file = open(out_path + "livoxRight-" + str(lm_counter) + ".pcd", 'w')
        print("WRITE FILE TO: " + out_path + "livoxRight-" + str(lr_counter) + ".pcd")
        lr_counter += 1

    if "Xeno" in filename:
        file = open(out_path + "xeno-" + str(x_counter) + ".pcd", 'w')
        print("WRITE FILE TO: " + out_path + "xeno-" + str(x_counter) + ".pcd")
        x_counter += 1

    file.write("VERSION .7\n")
    file.write("FIELDS x y z rbg\n")
    file.write("SIZE 4 4 4 4\n")  # bytesize. 4: single, 8: double
    file.write("TYPE F F F F\n")
    file.write("WIDTH " + str(len(x_B)) + "\n")
    file.write("HEIGHT 1\n")
    file.write("VIEWPOINT 0 0 0 1 0 0 0\n")  # keine Ahnung!
    file.write("POINTS " + str(len(x_B)) + "\n")
    file.write("HEIGHT 1\n")
    file.write("DATA ascii\n")
    for k in range(len(x_B)):
        file.write(str(x_B[k]) + " " + str(y_B[k]) + " " + str(z_B[k]) + " " + str(I_B[k]) + "\n")

    print("Finished: " + str(file.name))
    file.close()

print("FINISHED CONVERTING!")
print("!!!!!!!!!!!!!!!!!!!!")