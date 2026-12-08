# from PIL import Image
#
# image = Image.open('./pic/ahmet-yuksek-kBzFl_7SFSM-unsplash.jpg')
#
# print(image.size)
# print(image.format)
# print(image.mode)
# print(dir(image))

# from PIL import Image, ImageFilter
#
# image = Image.open('./pic/ahmet-yuksek-kBzFl_7SFSM-unsplash.jpg')
# filter = image.filter(ImageFilter.SMOOTH)
# filter.save("SMOOTH.png", "png")

# from PIL import Image
#
# image = Image.open('./pic/ahmet-yuksek-kBzFl_7SFSM-unsplash.jpg')
# filter = image.convert('L')
# filter.save("Grey.png", "png")


from PIL import Image

image = Image.open('./pic/ahmet-yuksek-kBzFl_7SFSM-unsplash.jpg')
filter = image.convert('L')
filter.save("Grey.png", "png")
