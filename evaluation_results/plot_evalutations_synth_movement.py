#!/usr/bin/env python3

import pandas as pd
import numpy as np
from matplotlib import pyplot as plt

def print_stuff(path):
    df = pd.read_csv(path)

    plt.grid()
    plt.scatter(df.meter, df.rmse, marker='x', color='green')
    plt.plot(np.array(df.meter), np.array(df.rmse), color='green')

    plt.xlabel("offset (m)")
    plt.ylabel("RMSE")

    plt.show()


print_stuff('synth_movement.csv')
#print_stuff('wtd_blickfeld_livox_voxel_size.csv')
#print_stuff('wtd_cepton_blickfeld_voxel_size.csv')
#print_stuff('wtd_cepton_livox_voxel_size.csv')
#print_stuff('wtd_livox_blickfeld_voxel_size.csv')
#print_stuff('wtd_livox_cepton_voxel_size.csv')
