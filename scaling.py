import cv2
img=cv2.imread('image.jpg')
out=cv2.resize(img,None,fx=8,fy=5)
cv2.imshow('Scaled'
,out)
cv2.waitKey(0)
cv2.destroyAllWindows()