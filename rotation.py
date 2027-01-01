import cv2
img=cv2.imread('image.jpg')
M=cv2.getRotationMatrix2D((img.shape[1]//2,img.shape[0]//2),45,1)
out=cv2.warpAffine(img,M,(img.shape[1],img.shape[0]))
cv2.imshow('Rotated'
,out)
cv2.waitKey(0)
cv2.destroyAllWindows()