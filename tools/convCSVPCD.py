#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Mon Jul 12 07:54:48 2021

@author: ubuntu
"""

import numpy as np
import pandas
import os

data_path = 'data/'
files = os.listdir(data_path)

for file in files:
    name = str(file)
    inputFile = data_path + name
    # inputFile = 'data/Blickfeld001.csv'
    outputFile = data_path + name + '.pcd'

    # read Data
    table = pandas.read_csv(inputFile, header=1)

    x_B = table['x']
    y_B = table['y']
    z_B = table['z']
    I_B = table['intensity']

    f = open(outputFile, 'w')
    f.write("VERSION .7\n")
    f.write("FIELDS x y z rbg\n")
    f.write("SIZE 4 4 4 4\n")  # bytesize. 4: single, 8: double
    f.write("TYPE F F F F\n")
    f.write("WIDTH " + str(len(x_B)) + "\n")
    f.write("HEIGHT 1\n")
    f.write("VIEWPOINT 0 0 0 1 0 0 0\n")  # keine Ahnung!
    f.write("POINTS " + str(len(x_B)) + "\n")
    f.write("HEIGHT 1\n")
    f.write("DATA ascii\n")
    for k in range(len(x_B)):
        f.write(str(x_B[k]) + " " + str(y_B[k]) + " " + str(z_B[k]) + " " + str(I_B[k]) + "\n")

    print("Finished: " + outputFile)
    f.close()

print("FINISHED CONVERTING!")
print("!!!!!!!!!!!!!!!!!!!!")