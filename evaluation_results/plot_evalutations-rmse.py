#!/usr/bin/env python3

import pandas as pd
import numpy as np
from matplotlib import pyplot as plt


df_BC = pd.read_csv('wtd_blickfeld_cepton_voxel_size.csv')
df_BL = pd.read_csv('wtd_blickfeld_livox_voxel_size.csv')
df_CB = pd.read_csv('wtd_cepton_blickfeld_voxel_size.csv')
df_CL = pd.read_csv('wtd_cepton_livox_voxel_size.csv')
df_LB = pd.read_csv('wtd_livox_blickfeld_voxel_size.csv')
df_LC = pd.read_csv('wtd_livox_cepton_voxel_size.csv')

# plt.gcf().set_size_inches(5, 4)
plt.grid()
# plt.xlim(2.0, 0.205) # 0.025
plt.xlim(2.0, 0.0)
plt.scatter(np.array(df_BC.voxel_size), np.array(df_BC.error), label='Blickfeld to Cepton', marker='X',zorder=10)
plt.scatter(np.array(df_BL.voxel_size), np.array(df_BL.error), label='Blickfeld to Livox',  marker='D',zorder=11)
plt.scatter(np.array(df_CB.voxel_size), np.array(df_CB.error), label='Cepton to Blickfeld', marker='P',zorder=12)
plt.scatter(np.array(df_CL.voxel_size), np.array(df_CL.error), label='Cepton to Livox',     marker='s',zorder=13)
plt.scatter(np.array(df_LB.voxel_size), np.array(df_LB.error), label='Livox to Blickfeld',  marker='o',zorder=14)
plt.scatter(np.array(df_LC.voxel_size), np.array(df_LC.error), label='Livox to Cepton',     marker='^',zorder=15)


plt.plot(np.array(df_BC.voxel_size), np.array(df_BC.error),zorder=10)
plt.plot(np.array(df_BL.voxel_size), np.array(df_BL.error),zorder=11)
plt.plot(np.array(df_CB.voxel_size), np.array(df_CB.error),zorder=12)
plt.plot(np.array(df_CL.voxel_size), np.array(df_CL.error),zorder=13)
plt.plot(np.array(df_LB.voxel_size), np.array(df_LB.error),zorder=14)
plt.plot(np.array(df_LC.voxel_size), np.array(df_LC.error),zorder=15)


plt.xlabel("Voxel Size (m)")
plt.ylabel("RMSE")
plt.legend()
plt.show()