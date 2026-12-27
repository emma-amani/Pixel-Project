import numpy as np
import matplotlib.pyplot as plt
from PIL import Image

k= 0.01
t = np.linspace(0, 300, 100)
dye = 0.85 * np.exp(-k *t)


plt.plot(t, dye)
plt.xlabel("Time")
plt.ylabel("Dye Concentration")
plt.title("Fade Effect")
plt.show()