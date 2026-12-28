import numpy as np
from PIL import Image

t = np.load("outputs/exposure_times.npy")
step = max(t.shape) // 400
small = t[::step, ::step]

fabric = np.array([0.95, 0.95, 0.95])
K = np.array([[0.010, 0.002, 0.001],
              [0.002, 0.012, 0.003],
              [0.000, 0.002, 0.008]])

shirt_frames = []
for second in range(0, int(t.max()) + 6 ,5):
   time_on = np.minimum(small, second)
   dye_now = 0.85 * np.exp(-(time_on @ K.T))
   shirt_now = (1-dye_now) * fabric
   frame = (shirt_now * 255).astype(np.uint8)
   shirt_frames.append(Image.fromarray(frame))

shirt_frames += [shirt_frames[-1]] * 20
shirt_frames[0].save("outputs/shirt_projection.gif", save_all=True, append_images=shirt_frames[1:], duration=100, loop=0)

print ("shirt animation saved")