import numpy as np
from PIL import Image
import matplotlib.pyplot as plt

# load the photo and turn it into dye amounts
img = Image.open("Images/test.png")
img = img.convert("RGB")
CMY = 1 - np.array(img) / 255
dye = 0.75 * CMY + 0.1

# what we want the shirt to look like
fabric = np.array([0.95, 0.95, 0.95])
RGB = 1 - dye
shirt = RGB * fabric

# how fast each light fades each dye (placeholder numbers)
# rows: C, M, Y dyes. columns: red, green, blue light
K = np.array([[0.010, 0.002, 0.001],
              [0.002, 0.012, 0.003],
              [0.000, 0.002, 0.008]])

# solve for the seconds of red, green and blue light
need = np.log(0.85 / dye)
t = need @ np.linalg.inv(K).T
print("lowest time:", t.min())
print("percent negative:", (t < 0).mean() * 100)
t = np.clip(t, 0, None)
print("longest exposure (seconds):", t.max())

# simulate what the light would really give us
dye_real = 0.85 * np.exp(-(t @ K.T))
shirt_real = (1 - dye_real) * fabric
print("average error:", np.abs(dye_real - dye).mean())

# save the outputs
preview = (shirt_real * 255).astype(np.uint8)
Image.fromarray(preview).save("outputs/shirt_preview.png")

red = (t[:,:,0] / t.max() * 255).astype(np.uint8)
Image.fromarray(red).save("outputs/red_light.png")

green = (t[:,:,1] / t.max() * 255).astype(np.uint8)
Image.fromarray(green).save("outputs/green_light.png")

blue = (t[:,:,2] / t.max() * 255).astype(np.uint8)
Image.fromarray(blue).save("outputs/blue_light.png")

np.save("outputs/exposure_times.npy", t)

# comparison picture
plt.figure(figsize=(12, 4))

plt.subplot(1, 3, 1)
plt.imshow(img)
plt.title("Original")
plt.axis("off")

plt.subplot(1, 3, 2)
plt.imshow(shirt)
plt.title("Shirt goal")
plt.axis("off")

plt.subplot(1, 3, 3)
plt.imshow(shirt_real)
plt.title("After light exposure")
plt.axis("off")

plt.savefig("outputs/comparison.png")
plt.show()
