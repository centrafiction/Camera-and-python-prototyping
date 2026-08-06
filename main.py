import cv2
import time
import numpy as np
import mediapipe as mp
from mediapipe.tasks import python

#Create Hand Landmarker
base_options = python.BaseOptions(model_asset_path="hand_landmarker.task")

options = python.vision.HandLandmarkerOptions(base_options=base_options, num_hands=2, running_mode=python.vision.RunningMode.VIDEO)

hand_landmarker = python.vision.HandLandmarker.create_from_options(options)

#OPEN WEBCAM
frame_timestamp=0

cap = cv2.VideoCapture(0)
cap.set(3, 1280)
cap.set(4, 720)
while True:
    ret, frame = cap.read()
    if not ret:
        break

    
    frame = cv2.flip(frame, 1)
    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    # CONVERT TO MEDIAPIPE IMAGE
    mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb_frame)
    #detect hands
    #result = hand_landmarker.detect_for_video(mp_image)
    result = hand_landmarker.detect_for_video(mp_image, frame_timestamp)
    frame_timestamp +=1

    #draw landmarks
    if result.hand_landmarks:

        for hand_landmarks, handedness in zip(result.hand_landmarks, result.handedness):
            hand_name = handedness[0].category_name #"left" or "right"
            #convert landmarks to pixel coordinates
            h,w,c = frame.shape

            for landmark in hand_landmarks:
                x = int(landmark.x * w)
                y = int(landmark.y * h)
                cv2.circle(frame, (x,y), 9, (140, 45, 69), -3) #ITS BGR NOR RGB


    cv2.imshow("frame", frame)

    if cv2.waitKey(1) == ord("q"):
        break


cap.release()
cv2.destroyAllWindows