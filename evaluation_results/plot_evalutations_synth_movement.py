#!/usr/bin/env python3

import pandas as pd
from matplotlib import pyplot as plt

def print_stuff(path):
    df = pd.read_csv(path)

#    fig = plt.figure() # Create matplotlib figure


#    width = 0.4

    plt.plot(df.meter, df.rmse, 'r-o')
    plt.show()


print_stuff('synth_movement.csv')
#print_stuff('wtd_blickfeld_livox_voxel_size.csv')
#print_stuff('wtd_cepton_blickfeld_voxel_size.csv')
#print_stuff('wtd_cepton_livox_voxel_size.csv')
#print_stuff('wtd_livox_blickfeld_voxel_size.csv')
#print_stuff('wtd_livox_cepton_voxel_size.csv')
