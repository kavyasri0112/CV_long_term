import cv2

img = cv2.imread(r"C:\Users\hp\OneDrive\Desktop\Computer_Vision_work\img\tree.jpg", 1)
#imread will take two parameters
#1st parameter is image path,
#2nd parameter is flag 0, 1, -1
print(img)
cv2.imshow('window_name', img)
#display the image
#2 parameters as inpout
#1st parameter is window name
#2nd parameter is variable
#hold
cv2.waitKey(1)
cv2.destroyAllWindows()
