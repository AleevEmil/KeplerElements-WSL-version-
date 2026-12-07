import numpy as np
import matplotlib.pyplot as plt
import orbit_py

# Задание констант и орбит
mu = 3.986004418e14
Re = 6378137.0

# Высота перигея и апогея над поверхностью Земли
h_p = 400.0e3  # 400 км
h_a = 2000.0e3 # 2000 км

# Радиусы от центра Земли
rp = Re + h_p
ra = Re + h_a

a = (rp + ra) / 2.0
e = (ra - rp) / (ra + rp)
                   

kep0 = orbit_py.KeplerElements()
kep0.a = a
kep0.e = e
kep0.i = np.radians(63.4)        
kep0.RAAN = np.radians(45.0)     
kep0.w = np.radians(270.0)       
kep0.nu = np.radians(0.0)        

print(f"Заданая орбита: a = {a/1000:.0f} км, e = {e:.2f}")

# kep.elem -> (r, v)
state0 = orbit_py.kep_to_rv(kep0, mu)
r0 = state0.r
v0 = state0.v

T = 2 * np.pi * np.sqrt(a**3 / mu)  
print(f"Период орбиты: {T/3600:.2f} часов")

# Интегрируем на 50 витков (шаг 10 секунд)
dt = 10.0
num_orbits = 50
num_steps = int((num_orbits * T) / dt)


traj = orbit_py.integrate_j2(r0, v0, dt, num_steps, mu)


# Извлекаем данные для графиков 
time_hours = np.array(traj.time) / 3600.0                             # из каждого kep достаём нужное поле
a_vals = np.array([kep.a for kep in traj.elements]) / 1000.0 # в км
e_vals = np.array([kep.e for kep in traj.elements]) 
i_vals = np.degrees([kep.i for kep in traj.elements])
RAAN_vals = np.degrees([kep.RAAN for kep in traj.elements])
w_vals = np.degrees([kep.w for kep in traj.elements])
nu_vals = np.degrees([kep.nu for kep in traj.elements])

# Строим графики 
fig, axs = plt.subplots(3, 2, figsize=(15, 12))
fig.suptitle(f'Изменение кеплеровых элементов орбиты под действием 2-ой зональной гармоники ({num_orbits} витков)', fontsize=16)

# a
axs[0, 0].plot(time_hours, a_vals, 'b-', linewidth=1)
axs[0, 0].set_ylabel('a, км')
axs[0, 0].grid(True)

# e
axs[0, 1].plot(time_hours, e_vals, 'r-', linewidth=1)
axs[0, 1].set_ylabel('e')
axs[0, 1].grid(True)

# i
axs[1, 0].plot(time_hours, i_vals, 'g-', linewidth=1)
axs[1, 0].set_ylabel('i, град')
axs[1, 0].grid(True)

# RAAN
axs[1, 1].plot(time_hours, RAAN_vals, 'm-', linewidth=1.5)
axs[1, 1].set_ylabel('RAAN, град')
axs[1, 1].grid(True)

# w
axs[2, 0].plot(time_hours, w_vals, 'c-', linewidth=1)
axs[2, 0].set_ylabel('w, град')
axs[2, 0].set_xlabel('Время, часы')
axs[2, 0].grid(True)

# nu
axs[2, 1].plot(time_hours, nu_vals, 'k-', linewidth=0.5)
axs[2, 1].set_ylabel('nu, град')
axs[2, 1].set_xlabel('Время, часы')
axs[2, 1].grid(True)

plt.tight_layout()
print("Сохранение графиков в файл orbit_plots.png")
plt.savefig('orbit_plots.png', dpi=300, bbox_inches='tight')