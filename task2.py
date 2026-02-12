import cv2

cam = cv2.VideoCapture(r'vid\truewords.mp4')

while True:
    ret, frame = cam.read()

    if not ret:
        print("Video finished")
        break

    cv2.imshow('Video Window', frame)

    gray = cv2.cvtColor(frame,cv2.COLOR_BGR2GRAY)
    
    cv2.putText(gray,"Jaya",(10, 50), cv2.FONT_HERSHEY_SIMPLEX, 1.5, 100, 2, cv2.LINE_AA)
    cv2.rectangle(gray, (50,50), (200,70),100, 3)
    cv2.line(gray,(50,70),(200,50),100,3)
    cv2.circle(gray,(50,70),(50),100,3)
    cv2.rectangle(gray, (250,50), (350,150),100,3)
    
    cv2.imshow('My_Video', gray)
    

    if cv2.waitKey(25) & 0xFF == ord('q'):
        break
cam.release()
cv2.waitKey(2000)
cv2.destroyAllWindows()
