
from PIL import Image

print("Hello World")
im = Image.open("test.jpg")

# Split channels
R, G, B = im.split()

# Get pixel data as lists
r_data = list(R.getdata())
g_data = list(G.getdata())
b_data = list(B.getdata())

# Compute grayscale average for each pixel
final_pixels = []
for i in range(len(r_data)):
    final_pixels.append((max(r_data[i] + g_data[i] + b_data[i]) + min(r_data[i] + g_data[i] + b_data[i])//2 ))

# Create a new grayscale image from final_pixels
gray = Image.new("L", im.size)
gray.putdata(final_pixels)

# Put grayscale image back into all 3 channels
new_R = gray.copy()
new_G = gray.copy()
new_B = gray.copy()

# Merge them back
final_im = Image.merge("RGB", (new_R, new_G, new_B))
final_im.show()
