import open3d as o3d
import pandas as pd

# Stupid converter of point clouds

# Blickfeld
file = pd.read_csv("data/BlickfeldLidar-192.168.1.30-58.csv",header=[1], skiprows=[2])
keep_col = ['x', 'y', 'z']

file = file[keep_col]
file = file[(file != 0).all(1)] # remove zeros

file.to_csv("blickfeld.xyz", sep=' ', header=False, index=False)

# Cepton
file = pd.read_csv("data/CeptonLidar-36.csv",header=[1], skiprows=[2])
keep_col = ['x', 'y', 'z']

file = file[keep_col]
file = file[(file != 0).all(1)] # remove zeros

file.to_csv("cepton.xyz", sep=' ', header=False, index=False)

# Livox
file = pd.read_csv("data/LivoxLidar-1LVDG1F0062EUR2-25.csv",header=[1], skiprows=[2])
keep_col = ['x', 'y', 'z']

file = file[keep_col]
file = file[(file != 0).all(1)] # remove zeros

file.to_csv("livox.xyz", sep=' ', header=False, index=False)

# Xeno
file = pd.read_csv("data/XenoLidar-192.168.1.50-0.csv",header=[1], skiprows=[2])
keep_col = ['x', 'y', 'z']

file = file[keep_col]
file = file[(file != 0).all(1)] # remove zeros

file.to_csv("xeno.xyz", sep=' ', header=False, index=False)