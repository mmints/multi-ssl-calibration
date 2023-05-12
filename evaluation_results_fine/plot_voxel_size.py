#!/usr/bin/env python3

import pandas as pd
import numpy as np
from matplotlib import pyplot as plt


df_BC = pd.read_csv('voxel_size_blickfeld.csv')
df_BL = pd.read_csv('voxel_size_cepton.csv')
df_CB = pd.read_csv('voxel_size_livox.csv')


# plt.gcf().set_size_inches(5, 4)
plt.grid()
# plt.xlim(2.0, 0.205) # 0.025
plt.xlim(2.0, 0.0)
plt.scatter(df_BC.voxel_size, df_BC.point_count, label='Blickfeld', marker='x',zorder=10)
plt.scatter(df_BL.voxel_size, df_BL.point_count, label='Cepton', marker='_',zorder=11)
plt.scatter(df_CB.voxel_size, df_CB.point_count, label='Livox', marker='.',zorder=12)


plt.plot(np.array(df_BC.voxel_size), np.array(df_BC.point_count),zorder=10)
plt.plot(np.array(df_BL.voxel_size), np.array(df_BL.point_count),zorder=11)
plt.plot(np.array(df_CB.voxel_size), np.array(df_CB.point_count),zorder=12)

#plt.yscale('log')

plt.xlabel("Voxel Size (m)")
plt.ylabel("Point Count")
plt.legend()
plt.show()