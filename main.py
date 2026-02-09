import cv2 as cv
from util import get_limits
from PIL import Image

capture = cv.VideoCapture(0)

yellow = [0,255,255]

while True:

    isTrue, frame = capture.read()

    hsv_image = cv.cvtColor(frame, cv.COLOR_BGR2HSV)

    lowerLimit, upperLimit = get_limits(yellow)

    mask = cv.inRange(hsv_image,lowerLimit, upperLimit)
    
    mask_ = Image.fromarray(mask)

    bbox = mask_.getbbox()

    print(bbox)

    if bbox is not None:
        x1, y1 ,x2, y2 = bbox
        frame = cv.rectangle(frame, (x1,y1), (x2,y2), (0,255,0),5)

    cv.imshow("Captura en vivo", frame)

    if cv.waitKey(20) & 0xFF == ord("d"): 
        break

capture.release()
cv.destroyAllWindows()
