import cv2

img = cv2.imread(r'img\lotus.jpg', 0)
cv2.imshow('window name', img)

cv2.line(img,(50,70),(200,50),(255,0,0),5)
#6 parameters
#1 image, start point, endpoint, colour, thickness or
cv2.rectangle(img,(250,50),(350,150),(255,0,0),5)
cv2.rectangle(img,(50,70),(200,50),(255,0,0),5)
cv2.circle(img,(50,70),(50),(255,0,0),5)
cv2.putText(img, "kavya", (10,50), cv2.FONT_HERSHEY_SIMPLEX, 1.5, (255,0,0), 2, cv2.LINE_AA )
cv2.imshow('window2',img)
cv2.imwrite(r'img\new_lotus.jpg', img)#inwrite is to save the image

cv2.waitKey(200)
cv2.destroyAllWindows()

