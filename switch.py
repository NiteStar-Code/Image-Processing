from PIL import Image

im = Image.open("test.jpg")
r,g,b = im.split()
im = Image.merge("RGB",(g,b,r))
im.show()
