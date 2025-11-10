import numpy as np
import matplotlib.pyplot as plt

epsilon0 = 8.854e-12  # vacuum permittivity (F/m)
k = 1 / (4 * np.pi * epsilon0)

q1 = 1.0      # Coulombs
q2 = -1.0
r1_pos = np.array([-0.05, 0.0])  # meters
r2_pos = np.array([0.05, 0.0])

dx = dy = 0.001  # 0.1 cm
x = np.arange(-0.1, 0.1 + dx, dx)
y = np.arange(-0.1, 0.1 + dy, dy)
X, Y = np.meshgrid(x, y)

# distance to each charge
r_min = 0.001  # 1 mm

def distance_with_cutoff(X, Y, xq, yq, r_min):
    r = np.sqrt((X - xq)**2 + (Y - yq)**2)
    return np.maximum(r, r_min)

r1 = distance_with_cutoff(X, Y, r1_pos[0], r1_pos[1], r_min)
r2 = distance_with_cutoff(X, Y, r2_pos[0], r2_pos[1], r_min)

# Potential 
V = k * (q1 / r1 + q2 / r2)

# pt a
plt.figure(figsize=(6, 5))

contour = plt.contourf(X, Y, V, levels=100)
cbar = plt.colorbar(contour)

plt.plot(r1_pos[0], r1_pos[1])
plt.plot(r2_pos[0], r2_pos[1])


plt.savefig('potential.png')
plt.close()

# pt b
dV_dy, dV_dx = np.gradient(V, dy, dx)

Ex = -dV_dx
Ey = -dV_dy

step = 8 # arrows
Xq = X[::step, ::step]
Yq = Y[::step, ::step]
Exq = Ex[::step, ::step]
Eyq = Ey[::step, ::step]

E_mag = np.sqrt(Exq**2 + Eyq**2)

contour = plt.contourf(X, Y, V, levels=80)
cbar = plt.colorbar(contour)

plt.quiver(Xq, Yq, Exq, Eyq)

# charges
plt.plot(r1_pos[0], r1_pos[1])
plt.plot(r2_pos[0], r2_pos[1])

ref_E = 5e6  
plt.quiver(-0.09, 0.09, ref_E, 0)

plt.savefig('efield.png')
plt.close()
# idk whats wrong it should curveeee