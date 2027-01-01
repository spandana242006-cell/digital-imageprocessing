import cv2
import numpy as np
img=cv2.imread('image.jpg')
M=np.float32([[1,0,20],[0,1,30]])
out=cv2.warpAffine(img,M,(img.shape[1],img.shape[0]))
cv2.imshow('Translated'
,out)
cv2.waitKey(0)
cv2.destroyAllWindows()
