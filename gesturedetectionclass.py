import math
import numpy as np

#fucntions for finding the absolute distance of two points of the hand landmark
def distance(point1, point2):
    return math.sqrt(
        (point1.x - point2.x) **2 +
        (point1.y - point2.y) ** 2
)

class HandLandmarks:
    def __init__(self, hand_landmarks):

        self.wrist = hand_landmarks[0]

        self.thumb_cmc = hand_landmarks[1]
        self.thumb_mcp = hand_landmarks[2]
        self.thumb_dip = hand_landmarks[3]
        self.thumb_tip = hand_landmarks[4]

        self.index_mcp = hand_landmarks[5] 
        self.index_pip = hand_landmarks[6]
        self.index_dip = hand_landmarks[7]
        self.index_tip = hand_landmarks[8]

        self.middle_mcp = hand_landmarks[9] #palm originally
        self.middle_pip = hand_landmarks[10]
        self.middle_dip = hand_landmarks[11]
        self.middle_tip = hand_landmarks[12]

        self.ring_mcp = hand_landmarks[13]
        self.ring_pip = hand_landmarks[14]
        self.ring_dip = hand_landmarks[15]
        self.ring_tip = hand_landmarks[16]

        self.pinky_mcp = hand_landmarks[17]
        self.pinky_pip = hand_landmarks[18]
        self.pinky_dip = hand_landmarks[19]
        self.pinky_tip = hand_landmarks[20]

        self.hand_size = self.findhandsize()

    def findhandsize(self):
        return distance(self.wrist,self.middle_mcp)

#Gestures
def thumb_touching_palm(hand):
    thumb_distance = distance(hand.thumb_tip,hand.middle_mcp)
    ratio = thumb_distance / hand.hand_size
    return ratio < 0.25

def index_touching_palm(hand):
    index_distance = distance(hand.index_tip, hand.index_mcp)
    ratio = index_distance / hand.hand_size
    return ratio < 0.25

def clock_it(hand):
    clock_it_distance = distance(hand.thumb_tip, hand.index_tip)
    ratio = clock_it_distance / hand.hand_size
    return ratio < 0.1

def hand_tilt(hand):
    dx = hand.pinky_mcp.x - hand.index_mcp.x
    dy = hand.pinky_mcp.y - hand.index_mcp.y

    angle = math.degrees(math.atan2(dy,dx))
    

    return angle

def angle_difference(angle,neutral):
    difference = angle - neutral

    while difference > 180:
        difference -=360
    while difference < -180:
        difference +=360
    return difference

def steering_value(difference):
    #difference = np.clip(difference, -45, 90)
    steering = int(
            np.interp(
                difference,
                [-60.189, 0, 89.748],
                [-32768, 0, 32767]
            )
        )
    if -4500 < steering < 4500:
        steering = 0

    return steering

#HARD LEFT 102.129
#NEUTRAL 162.318
#HARD RIGHT -107.934
'''
DIFFERENCE IS CALCULATED BYT DOING THE FOUND ANGLE MINUS THE NEUTRAL
BUT IT HAS TO BE BETWEEN 180 AND - 180
'''