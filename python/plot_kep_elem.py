import numpy as np
import matplotlib.pyplot as plt
import orbit_py

mu = 3.986004418e14
Re = 6378137.0

a = 15.0e6       
e = 0.5 

kep0 = orbit_py.KeplerElements()
kep0.a = a
kep0.e = e
kep0.i = np.radians(97.4)      
kep0.RAAN = np.radians(0.0)    
kep0.w = np.radians(90.0)         
kep0.nu = np.radians(0.0)         # Стартуем ровно из перигея

print(f"Задана орбита: a = {(a - Re)/1000:.1f} км над Землей, e = {e:.4f}")

state0 = orbit_py.kep_to_rv(kep0, mu)
r0 = state0.r
v0 = state0.v

T = 2 * np.pi * np.sqrt(a**3 / mu)

# Интегрируем на 50 витков (шаг 10 секунд)
dt = 10.0
num_orbits = 50
num_steps = int((num_orbits * T) / dt)

print(f"Запуск интегрирования на {num_orbits} витков ({num_steps} шагов)...")
traj = orbit_py.integrate_j2(r0, v0, dt, num_steps, mu)

time_hours = np.array(traj.time) / 3600.0

a = np.array([kep.a for kep in traj.elements]) / 1000.0 # в км
e = np.array([kep.e for kep in traj.elements])
i = np.degrees([kep.i for kep in traj.elements])
RAAN = np.degrees([kep.RAAN for kep in traj.elements])
w = np.degrees([kep.w for kep in traj.elements])
nu = np.degrees([kep.nu for kep in traj.elements])

fig, axs = plt.subplots(3, 2, figsize=(15, 12))
fig.suptitle(f'Эволюция элементов орбиты под действием J2 ({num_orbits} витков)', fontsize=16)

axs[0, 0].plot(time_hours, a, 'b-')
axs[0, 0].set_ylabel('a, км')
axs[0, 0].grid(True)

axs[0, 1].plot(time_hours, e, 'r-')
axs[0, 1].set_ylabel('e')
axs[0, 1].grid(True)

axs[1, 0].plot(time_hours, i, 'g-')
axs[1, 0].set_ylabel('i, град')
axs[1, 0].grid(True)

axs[1, 1].plot(time_hours, RAAN, 'm-')
axs[1, 1].set_ylabel('RAAN, град')
axs[1, 1].grid(True)

axs[2, 0].plot(time_hours, w, 'c-')
axs[2, 0].set_ylabel('w, град')
axs[2, 0].set_xlabel('Время, часы')
axs[2, 0].grid(True)

# Угол nu меняется быстро (от -180 до 180), поэтому строю "с разрывом"
axs[2, 1].plot(time_hours, nu, 'k-', linewidth=0.5)
axs[2, 1].set_ylabel('nu, град')
axs[2, 1].set_xlabel('Время, часы')
axs[2, 1].grid(True)

plt.tight_layout()
plt.savefig('orbit_plots.png', dpi=300, bbox_inches='tight')
print("Графики успешно сохранены в файл orbit_plots.png")