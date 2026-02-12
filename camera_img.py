import cv2

cam = cv2.VideoCapture(0)

while True:
    ret, frame = cam.read()

    cv2.putText(frame, "kavya", (10,50), cv2.FONT_HERSHEY_SIMPLEX, 1.5, (255,0,0), 2, cv2.LINE_AA )
    cv2.line(frame,(50,70),(200,50),(255,0,0),5)
    cv2.rectangle(frame,(50,70),(50,70),(255,0,0),5)
    cv2.circle(frame,(50,70),(50),(255,0,0),5)
    cv2.rectangle(frame,(250,50),(350,150),(255,0,0),5)
    cv2.imshow('camera', frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break
cam.release()
cv2.waitKey(2000)
cv2.destroyAllWindows()
