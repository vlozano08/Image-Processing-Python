# Image
from PIL import Image
Image.open(r'C:\Users\victo\Downloads\pythonLogo.jpg')

# Image Details
from PIL import Image
import cv2

img_cv = cv2.imread(r'C:\Users\victo\Downloads\pythonLogo.jpg')
img_rgb = cv2.cvtColor(img_cv, cv2.COLOR_BGR2RGB)


img = Image.fromarray(img_rgb)

print("File Format:", img.format)
print("Pixel Format:", img.mode)
print("Image size in pixels:", img.size)
print("Image Palette:", img.palette)


# Mirror Image
img = Image.open(r'C:\Users\victo\Downloads\pythonLogo.jpg')
mirror = img.transpose(Image.Transpose.FLIP_LEFT_RIGHT)
mirror.save(r'pythonLogoMirror.jpg')
Image.open('pythonLogoMirror.jpg')

#Image Watermarking
from PIL import ImageDraw, ImageFont

draw = ImageDraw.Draw(img)

text = "python image watermarking"
font = ImageFont.truetype('BrusselsCityPersonalUsed-L3Lon.otf', 50)

bbox = draw.textbbox((0, 0), text, font=font)
textWidth = bbox[2] - bbox[0]
textHeight = bbox[3] - bbox[1]


width, height = img.size

x = width/2 - textWidth/2
y = height - textHeight -230

draw.text((x,y) , text , font=font)

img.save(r'pythonLogoWaterMark.jpg')
Image.open('pythonLogoWaterMark.jpg')

#Image Word Art
import pywhatkit
pywhatkit.image_to_ascii_art('pythonLogo.jpg','pythonLogoArt')
readFile = open("pythonLogoArt.txt" , "r")
print(readFile.read())

# Image to pencil sketch
import cv2
from matplotlib import pyplot as plt

img1 = cv2.imread(r'C:\Users\victo\Downloads\pythonLogo.jpg')

plt.imshow(cv2.cvtColor(img1, cv2.COLOR_BGR2RGB))
plt.title("Original Logo")
plt.axis('off')

grayImg = cv2.cvtColor(img1, cv2.COLOR_BGR2GRAY)
invert = cv2.bitwise_not(grayImg)

blur = cv2.GaussianBlur(invert, (21,21), 0)
invertedBlur = cv2.bitwise_not(blur)
sketch = cv2.divide(grayImg, invertedBlur, scale=256.0)

cv2.imwrite('pythonLogoSketch.jpg', sketch)

plt.figure()
plt.imshow(sketch, cmap='gray')
plt.title("Sketch Logo")
plt.axis('off')

#Image to pdf
def imagesPDF(filename , output):
    images= []
    
    for file in filename:
        im = Image.open(file)
        im = im.convert('RGB')
        images.append(im)
        
        images[0].save(output, save_all=True , append_images=images[1:])
        print("Done")

imagesPDF(["pythonLogo.jpg" , "pythonLogoMirror.jpg" , "pythonLogoWaterMark.jpg" , "pythonLogoSketch.jpg"] , "output.pdf")

#Generate captcha from input
from captcha.image import ImageCaptcha

image = ImageCaptcha(width=400 , height=150)

captchaText = input("Enter captcha text:")

data = image.generate(captchaText)

image.write(captchaText , 'captchaImage.jpg')

Image.open('captchaImage.jpg')



