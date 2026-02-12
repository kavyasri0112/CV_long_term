import cv2
import numpy as np

cam = cv2.VideoCapture(0)

while True:
    ret, frame = cam.read()
    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
    #h = 0-180
    #s = 0-255
    #value = 0-255
    lower_blue = np.array([35,50,50]) #h - colour #s - shade #v - brightness
    upper_blue = np.array([85,255,255])

    mask = cv2.inRange(hsv, lower_blue, upper_blue)
    result = cv2.bitwise_and(frame, frame, mask = mask)
    cv2.imshow('window', result)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cam.release()
cv2.destroyAllWindows()


