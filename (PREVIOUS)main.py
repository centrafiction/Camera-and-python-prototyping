import cv2
import time
import numpy as np
import mediapipe as mp
from mediapipe.tasks import python

BaseOptions = python.BaseOptions()
HandLandMarker = mp.tasks.vision.HandLandmarker
HandLandMarkerOptions = mp.tasks.vision.HandLandmarkerOptions
HandLandMarkerResult = mp.tasks.vision.HandLandmarkerResult
VisionRunningMode = mp.tasks.vision.RunningMode

def print_result(result: HandLandMarker, output_image: mp.Image, timestampe_ms: int):
    print('Hand Landmarker result: {}'.format(result))

options = HandLandMarkerOptions(
    base_options=BaseOptions(model_asset_path='hand_landmarker.task'),
    running_mode=VisionRunningMode.LIVE_STREAM,
    result_callback=print_result
)
#with HandLandMarker.create_from_options(options) as landmarker:


cap = cv2.VideoCapture(0)
cap.set(3, 1280)
cap.set(4, 720)


def main():
    while True:
        ret, frame = cap.read()

        
        frame = cv2.flip(frame, 1)
        cv2.imshow("frame", frame)

        if cv2.waitKey(1) == ord("q"):
            break


cap.release()
cv2.destroyAllWindows


if __name__ == "__main__":
    main()