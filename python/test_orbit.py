import numpy as np
import pyvista as pv
import orbit_py

# 1. Константы и орбита
mu = 3.986004418e14
Re = 6378137.0
r_mag = Re + 400e3
v_mag = np.sqrt(mu / r_mag)
r0 = np.array([r_mag, 0.0, 0.0])
inc = np.radians(51.6)
v0 = np.array([0.0, v_mag * np.cos(inc), v_mag * np.sin(inc)])

T = 2 * np.pi * np.sqrt(r_mag**3 / mu)
num_steps = int((20 * T) / 10.0) # 20 витков

print("Расчет траектории (C++)...")
traj = orbit_py.integrate_j2(r0, v0, 10.0, num_steps, mu)
positions_km = np.array([[p[0]/1000.0, p[1]/1000.0, p[2]/1000.0] for p in traj.positions])
Re_km = Re / 1000.0

# 2. Настраиваем 3D-сцену
# off_screen=True позволяет рендерить сцену без открытия окна
plotter = pv.Plotter(off_screen=True) 
plotter.set_background("#07101d")

earth = pv.Sphere(radius=Re_km, theta_resolution=72, phi_resolution=72)
plotter.add_mesh(earth, color="#2b5b84", smooth_shading=True)

# Траектория
trajectory = pv.lines_from_points(positions_km)
plotter.add_mesh(trajectory, color="#61e5e9", line_width=2, opacity=0.4)

# Витки
orbit_indices = [int(T/10.0), int(5*T/10.0), int(10*T/10.0)]
colors = ["#ffd16b", "#ff6b6b", "#c8e56b"]
labels = ["Виток 1", "Виток 5", "Виток 10"]

for idx, color, label in zip(orbit_indices, colors, labels):
    if idx >= len(positions_km): continue
    end_idx = min(idx + int(T/10.0), len(positions_km))
    segment = positions_km[idx:end_idx]
    line = pv.lines_from_points(segment)
    plotter.add_mesh(line, color=color, line_width=5)
    
    center = np.mean(segment, axis=0)
    normal = np.cross(segment[0] - center, segment[1] - center)
    normal /= np.linalg.norm(normal)
    disk = pv.Disc(center=center, normal=normal, inner=0, outer=r_mag/1000.0 * 1.2)
    plotter.add_mesh(disk, color=color, opacity=0.1)

plotter.camera_position = [(30000, 30000, 20000), (0, 0, 0), (0, 0, 1)]

# 3. Сохраняем в HTML
print("Экспорт в HTML...")
try:
    plotter.export_html('orbit_3d.html')
    print("Готово! Файл orbit_3d.html создан. Откройте его в браузере Windows.")
except Exception as e:
    print(f"Ошибка экспорта HTML: {e}")