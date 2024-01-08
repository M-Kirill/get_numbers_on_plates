import matplotlib.pyplot as plt
import pytesseract
import cv2
import os
paths = [filename for filename in os.listdir('photos')]
pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'
def open_images(path : str):
    car_image = cv2.imread(path)
    car_image = cv2.cvtColor(car_image, cv2.COLOR_BGR2RGB)
    car_image = cv2.cvtColor(car_image, cv2.COLOR_RGB2GRAY)
    return  car_image

def finding_coordinations(img, opencv_haarcascade_russian_plate):
    detection = opencv_haarcascade_russian_plate.detectMultiScale(img, scaleFactor=1.05, minNeighbors=7 )
    for x,y,w,h in detection:
        position_of_plate = img[y+15:y+h-10, x+5:x+w-15]
    return position_of_plate

def crop_image(image, scale):
    width = int(image.shape[1] * scale / 100)
    lenght = int(image.shape[0] * scale / 100)
    inch = (width,lenght)
    resize_image = cv2.resize(image, inch, interpolation=cv2.INTER_LINEAR_EXACT)
    return resize_image


def main():
    car_image = open_images(f"photos/2772736e1955a47d69c66a8272761d45.jpg")
    opencv_haarcascade_russian_plate = cv2.CascadeClassifier("plate/haarcascade_russian_plate_number.xml")
    car_image = finding_coordinations(car_image, opencv_haarcascade_russian_plate)
    resize_img = crop_image(car_image, 155)

    con = " --psm 10 --oem 1 -c tessedit_char_whitelist=AaBвCcYyEeHKкMмOоPTтXxхUS0123456789"
    config = ('-l eng --oem 3 --psm 3')
    #text_on_plate = pytesseract.image_to_string(resize_img, config=con)
    #text_on_plate_in_boxes = pytesseract.image_to_boxes(car_image, config=con)
    #print(text_on_plate)
    #print(text_on_plate_in_boxes)
    #plt.imshow(resize_img, cmap="gray")
    #plt.show()


if __name__ == "__main__":
   main()