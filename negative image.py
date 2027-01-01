import cv2
img=cv2.imread('image.jpg')
negative=255-img
cv2.imshow('Original',img)
cv2.imshow('Negative',negative)
cv2.waitKey(0)
cv2.destroyAllWindows()