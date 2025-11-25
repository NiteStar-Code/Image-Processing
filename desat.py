from PIL import Image

im = Image.open("test.jpg")

# Split channels
R, G, B = im.split()

# Convert channel images to pixel lists
r_data = list(R.getdata())
g_data = list(G.getdata())
b_data = list(B.getdata())

final_pixels = []

# Apply your formula to each pixel
for i in range(len(r_data)):
    mx = max(r_data[i], g_data[i], b_data[i])
    mn = min(r_data[i], g_data[i], b_data[i])
    gray = (mx + mn) // 2   # Desaturation formula
    final_pixels.append(gray)

# Create grayscale image
gray = Image.new("L", im.size)
gray.putdata(final_pixels)

# Put grayscale into R/G/B channels
new_R = gray.copy()
new_G = gray.copy()
new_B = gray.copy()

# Merge back to RGB image
final_im = Image.merge("RGB", (new_R, new_G, new_B))
final_im.show()
