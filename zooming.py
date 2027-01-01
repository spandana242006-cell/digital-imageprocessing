import cv2
img=cv2.imread('image.jpg')
out=cv2.resize(img,None,fx=3,fy=3)
cv2.imshow('Zoom'
,out)
cv2.waitKey(0)
cv2.destroyAllWindows()