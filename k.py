from PIL import Image


image = Image.open("monro.jpg")
rotated_image = image.rotate(45)
rotated_image.save("rotated.jpg")


print(image.mode) 
rgb_image = image.convert("RGB")
rgb_image.save("1.jpg")
print(rgb_image.mode) 
print(image.mode) 


print(image.mode) 
red, blue, green = rgb_image.split()

red.save("2.jpg")
blue.save("3.jpg")
green.save("5.jpg")

image = Image.open("monro.jpg")
image.save("new.jpg")
image.save("another.jpg", format="JPEG")

#=========================================

parametrs = (200, 0, red.width, red.height)
cropped_red = red.crop(parametrs)

cropped_red.save("9.jpg")


parametrs2 = (100, 0, red.width-100, red.height)
cropped_red2 = red.crop(parametrs2)

cropped_red2.save("11.jpg")


image_red = Image.blend(cropped_red, cropped_red2, 0.5)
image_red.save("10.jpg")

#=========================================

parametrs3 = (0, 0, blue.width-200, blue.height)
cropped_blue3 = blue.crop(parametrs3)

cropped_blue3.save("12.jpg")


parametrs4 = (100, 0, blue.width-100, blue.height)
cropped_blue4 = blue.crop(parametrs4)

cropped_blue4.save("13.jpg")


image_blue = Image.blend(cropped_blue3, cropped_blue4, 0.5)
image_blue.save("14.jpg")

#==============================================

parametrs5 = (100, 0, green.width-100, green.height)
cropped_green5 = green.crop(parametrs5)

cropped_green5.save("15.jpg")

#=================================================

print(image.mode) 
image_red, image_blue, cropped_green5 = image.split()  
new_image = Image.merge("RGB", (image_red, image_blue, cropped_green5))
new_image.save("16.jpg")


print(image)


