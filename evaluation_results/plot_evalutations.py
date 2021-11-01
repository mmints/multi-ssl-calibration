#!/usr/bin/env python3

import pandas as pd
from matplotlib import pyplot as plt

df = pd.read_csv('campus_cepton_blickfeld_voxel_size.csv')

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
