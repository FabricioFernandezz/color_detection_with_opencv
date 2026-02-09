import cv2 as cv

capture = cv.VideoCapture(0)

while True:
    isTrue, frame = capture.read()

    if not isTrue:
        break


    sacar con la de 


capture.release()
cv.destroyAllWindows()