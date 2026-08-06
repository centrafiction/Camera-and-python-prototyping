import numpy as np
import cv2
#TECH WITH TIM TUTORIAL

cap = cv2.VideoCapture(0)
cap.set(3, 1280)
cap.set(4, 720)
while True:
    ret, frame = cap.read()

    
    frame = cv2.flip(frame, 1)
    cv2.imshow("frame", frame)

    if cv2.waitKey(1) == ord("q"):
        break


cap.release()
cv2.destroyAllWindows