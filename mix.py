import numpy as np

# rows: C, M, Y dyes. columns: red, green, blue light
K = np.array([[0.010, 0.002, 0.001],
              [0.002, 0.012, 0.003],
              [0.000, 0.002, 0.008]])

dye = np.array([0.5, 0.2, 0.6])   # C, M, Y we want for one pixel
need = np.log(0.85 / dye)         # how much fading each dye needs

t_mix = np.linalg.solve(K, need)  # solve for time needed for each dye to fade
print("Time needed for each dye to fade:", np.round(t_mix, 2))

t_old = np.array(need/ [0.01, 0.012, 0.008])  # old time values for each dye
print("Old time values for each dye:", np.round(t_old, 2))