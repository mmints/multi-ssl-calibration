#!/usr/bin/env python3

import pandas as pd
from matplotlib import pyplot as plt

def print_stuff(path):
    df = pd.read_csv(path)

    fig = plt.figure() # Create matplotlib figure

    ax = fig.add_subplot() # Create matplotlib axes
    ax2 = ax.twinx() # Create another axes that shares the same x-axis as ax.

    width = 0.4

    df.error.plot(kind='bar', color='red', ax=ax, width=width, position=1)
    df.calculation_time.plot(kind='bar', color='blue', ax=ax2, width=width, position=0)

    ax.set_ylabel('RMSE')
    ax2.set_ylabel('Time')

    ax.set_xticklabels(df.voxel_size)
    ax.legend()
    ax2.legend()

    plt.show()


print_stuff('wtd_blickfeld_cepton_voxel_size.csv')
#print_stuff('wtd_blickfeld_livox_voxel_size.csv')
#print_stuff('wtd_cepton_blickfeld_voxel_size.csv')
#print_stuff('wtd_cepton_livox_voxel_size.csv')
#print_stuff('wtd_livox_blickfeld_voxel_size.csv')
#print_stuff('wtd_livox_cepton_voxel_size.csv')
