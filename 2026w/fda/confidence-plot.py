from mpl_toolkits import mplot3d
import numpy as np
import matplotlib.pyplot as plt

fig = plt.figure()
ax = plt.axes(projection='3d')
ax.set_xlabel("input")
ax.set_ylabel("input")
ax.set_zlabel("output")

size = 300
length = 5
x = np.linspace(0, length, size)
y = np.linspace(0, length, size)
z = np.divide(x + y, x)

ax.plot3D(x, y, z, 'green')
plt.show()