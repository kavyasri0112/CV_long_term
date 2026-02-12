import cv2


img1 = cv2.imread(r"img\flower.jpg", 0)
img2 = cv2.imread(r"img\flower1.jpg", 0)
#imread will take two parameters
#1st parameter is image path
#2nd parameter is flag 0, 1, -1

print(img1)

combined = cv2.hconcat([img1, img2])
#hconcat is used to combine two images vertically

cv2.imshow('window_name', combined)
#display the image
#2 parameters as input
#1st parameter is window name
#2nd parameter is variable

cv2.waitKey(0)
cv2.destroyAllWindows()
