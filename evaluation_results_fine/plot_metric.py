#!/usr/bin/env python3

import pandas as pd
import numpy as np
from matplotlib import pyplot as plt


df = pd.read_csv('metric.csv')


# plt.gcf().set_size_inches(5, 4)
plt.grid()
# plt.xlim(2.0, 0.205) # 0.025
# plt.xlim(2.0, 0.0)
plt.scatter(df.transformation, df.x, label='X', marker='X', color="green"   , zorder=10)
plt.scatter(df.transformation, df.y, label='Y', marker='^', color="blue"    , zorder=11)
plt.scatter(df.transformation, df.z, label='Z', marker='o', color="red"     , zorder=12)


plt.plot(np.array(df.transformation), np.array(df.x), color="green", zorder=10)
plt.plot(np.array(df.transformation), np.array(df.y), color="blue" , zorder=11)
plt.plot(np.array(df.transformation), np.array(df.z), color="red"  , zorder=12)



plt.xlabel("offset (m)")
plt.ylabel("RMSE")
# plt.legend()
plt.show()