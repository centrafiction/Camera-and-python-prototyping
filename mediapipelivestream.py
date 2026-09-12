import cv2
import time
import numpy as np
import mediapipe as mp
from controller import *
from mediapipe.tasks import python
#from gesture_detection import *
from gesturedetectionclass import *

previous_rightthumb = False
previous_rightindex = False
previous_clockit = False
latest_result = None
def result_callback(result, output_image, timestamp_ms):
    global latest_result
    latest_result = result

#Create Hand Landmarker
base_options = python.BaseOptions(model_asset_path="hand_landmarker.task")

options = python.vision.HandLandmarkerOptions(
    base_options=base_options, 
    num_hands=2, 
    running_mode=python.vision.RunningMode.LIVE_STREAM,
    result_callback=result_callback
    )


hand_landmarker = python.vision.HandLandmarker.create_from_options(options)
# Hand connections (For drawing lines)
HAND_CONNECTIONS = [
    (0,1),(1,2),(2,3),(3,4),        # Thumb
    (0,5),(5,6),(6,7),(7,8),        # Index
    (5,9),(9,10),(10,11),(11,12),   # Middle
    (9,13),(13,14),(14,15),(15,16), # Ring
    (13,17),(17,18),(18,19),(19,20),# Pinky
    (0,17)                          # Palm base connection
]
def calibrate_steering():
    print("Put hand in HARD LEFT position")
    input("Press Enter...")
    left_angle = hand_tilt(hand)

    print("Put hand in NEUTRAL position")
    input("Press Enter...")
    neutral_angle = hand_tilt(hand)

    print("Put hand in HARD RIGHT position")
    input("Press Enter...")
    right_angle = hand_tilt(hand)

    print("Hard left:", left_angle)
    print("Neutral:", neutral_angle)
    print("Hard right:", right_angle)

    return left_angle, neutral_angle, right_angle
#OPEN WEBCAM
frame_timestamp = int(time.time() * 1000)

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
    hand_landmarker.detect_async(mp_image, frame_timestamp)
    frame_timestamp +=1

    #draw landmarks
    if latest_result is not None and latest_result.hand_landmarks:


        for hand_landmarks, handedness in zip(latest_result.hand_landmarks, latest_result.handedness):
            hand_name = handedness[0].category_name #"left" or "right"

            hand = HandLandmarks(hand_landmarks)

            if hand_name == "Left":
                hand_name = "Right"
            else:
                hand_name = "Left"
            #convert landmarks to pixel coordinates
            h,w,c = frame.shape



            for start, end in HAND_CONNECTIONS:

                start_landmark = hand_landmarks[start]
                end_landmark = hand_landmarks[end]

                start_x = int(start_landmark.x * w)
                start_y = int(start_landmark.y * h)

                end_x = int(end_landmark.x * w)
                end_y = int(end_landmark.y * h)

                cv2.line(
                    frame,
                    (start_x, start_y),
                    (end_x, end_y),
                    (0, 0, 0),
                    3
                )

            for landmark in hand_landmarks:
                #drawing circles on each joint or "landmark"
                x = int(landmark.x * w)
                y = int(landmark.y * h)
                cv2.circle(frame, (x,y), 9, (140, 45, 69), -1) #ITS BGR NOR RGB



                #wrist poistion
                wrist = hand_landmarks[0]
                wrist_x = int(wrist.x * w)
                wrist_y = int(wrist.y * h)

                #display left and right
                cv2.putText(frame, hand_name,
                        (wrist_x, wrist_y - 30), cv2.FONT_HERSHEY_DUPLEX, 1,
                        (69, 45, 140), 2)
                
            #Thumb gesture test
            #print("Za Handu")
            """
            if thumb_touching_palm(hand_landmarks):
                print("TOUCHING")
                press_cross()
            else:
                print("NOT TOUCHING")
                release_cross()
            """
            
 
            thumb_touching = thumb_touching_palm(hand)
            index_touching = index_touching_palm(hand)
            clock_it_touching = clock_it(hand)
            angle = hand_tilt(hand)
            difference = angle_difference(angle, 162.318)
            steering = steering_value(difference)
            #thumb gesture
            if hand_name == "Right":

                # index finger gesture
                if index_touching and not previous_rightindex:
                    print("R! pressed")
                    press_r1()
                elif not index_touching and previous_rightindex:
                    print("R1 released")
                    release_r1()
                if clock_it_touching and not previous_clockit:
                    print("Clock it nigga")
                    press_cross()
                elif not clock_it_touching and previous_clockit:
                    print("not clocking it")
                    release_cross()
                previous_clockit = clock_it_touching
                #previous_rightthumb = thumb_touching
                previous_rightindex = index_touching
            elif hand_name == "Left":
                if thumb_touching and not previous_rightthumb:
                    print("Cross Pressed")
                    press_cross()
                elif not thumb_touching and previous_rightthumb:
                    print("Cross released")
                    release_cross()
                
                #print("Hand Angle:", angle)
                #print("Difference:", difference)
                print("Steering:", steering)
                rev_steer = -steering
                left_stick_motion(rev_steer)
                #calibrate_steering()
                previous_rightthumb = thumb_touching    
                
            



    cv2.imshow("frame", frame)

    if cv2.waitKey(1) == ord("q"):
        break


cap.release()
cv2.destroyAllWindows