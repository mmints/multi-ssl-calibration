#!/usr/bin/env python3

import pandas as pd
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
plt.scatter(df_BC.voxel_size, df_BC.error, label='Blickfeld to Cepton', marker='x',zorder=10)
plt.scatter(df_BL.voxel_size, df_BL.error, label='Blickfeld to Livox', marker='x',zorder=11)
plt.scatter(df_CB.voxel_size, df_CB.error, label='Cepton to Blickfeld', marker='x',zorder=12)
plt.scatter(df_CL.voxel_size, df_CL.error, label='Cepton to Livox', marker='x',zorder=13)
plt.scatter(df_LB.voxel_size, df_LB.error, label='Livox to Blickfeld', marker='x',zorder=14)
plt.scatter(df_LC.voxel_size, df_LC.error, label='Livox to Cepton', marker='x',zorder=15)


plt.plot(df_BC.voxel_size, df_BC.error,zorder=10)
plt.plot(df_BL.voxel_size, df_BL.error,zorder=11)
plt.plot(df_CB.voxel_size, df_CB.error,zorder=12)
plt.plot(df_CL.voxel_size, df_CL.error,zorder=13)
plt.plot(df_LB.voxel_size, df_LB.error,zorder=14)
plt.plot(df_LC.voxel_size, df_LC.error,zorder=15)


plt.xlabel("Voxel Size (m)")
plt.ylabel("RMSE")
plt.legend()
plt.show()