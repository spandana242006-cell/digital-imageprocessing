import cv2
img=cv2.imread('image.jpg')
h=cv2.flip(img,1)
v=cv2.flip(img,0)
b=cv2.flip(img,-1)
cv2.imshow('Horizontal'
,h)
cv2.imshow('Vertical'
,v)
cv2.imshow('Both'
,b)
cv2.waitKey(0)
cv2.destroyAllWindows()
