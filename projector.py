import numpy as np
from PIL import Image

t = np.load("outputs/exposure_times.npy")
print(t.shape, t.max())

step = max(t.shape) // 400
small = t[::step, ::step]

frames = []
for second in range(0, int(t.max()) + 6 ,5):
    on = small > second
    frame = (on * 255).astype(np.uint8)
    frames.append(Image.fromarray(frame))
frames[0].save("outputs/projection.gif", save_all=True, append_images=frames[1:], duration=100, loop=0)

print(len(frames) , "frames saved")