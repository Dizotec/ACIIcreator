import cv2
import os 
f1 = input("Enter file name or path -->:")
string = " `.,-':<>;+!*/?%&98#"
coef = 255 / (len(string) - 1)
image = cv2.imread(f1)
height, width, channels = image.shape
gray_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
with open("ASCII2_Art.txt", "w") as file:
    for y in range(0, height - 1, 8):
        s = ""
        for x in range(0, width - 1, 4):
                s += string[len(string) - int(gray_image[y, x] / coef) - 1]
        if len(s) != 0:
            file.write(s + "\n")
os.startfile("ASCII2_Art.txt")
