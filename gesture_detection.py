import math

def distance(point1, point2):
    return math.sqrt(
        (point1.x - point2.x) **2 +
        (point1.y - point2.y) ** 2
    )
#Mediapipe distances are normalised so 0.0 to 1.0
def thumb_touching_palm(hand_landmarks):
    thumb_tip = hand_landmarks[4]
    palm = hand_landmarks[9]

    wrist = hand_landmarks[0]
    middle_base = hand_landmarks[9]


    thumb_distance = distance(thumb_tip, palm)
    hand_size = distance(wrist, middle_base)

    ratio = thumb_distance / hand_size

    return ratio < 0.25
    """
    #This is for testing to see distance nad hand size to find the perfect ratio
    print("Ratio: ", ratio)
    print("Thumb Distance: ", thumb_distance)
    print("Hand Size:", hand_size)
    if thumb_distance < 0.04:
        print("TOUCHING", thumb_distance)
        return True
    else:
        print("NOT TOUCHING", thumb_distance)
        return False
    """
def index_touching_palm(hand_landmarks):
    index_tip = hand_landmarks[8]
    index_mcp = hand_landmarks[5]

    wrist = hand_landmarks[0]
    middle_base = hand_landmarks[9]


    index_distance = distance(index_tip, index_mcp)
    hand_size = distance(wrist, middle_base)

    ratio = index_distance / hand_size

    return ratio < 0.25

def clock_it(hand_landmarks):
    index_tip = hand_landmarks[8]
    thumb_tip = hand_landmarks[4]

    wrist = hand_landmarks[0]
    middle_base = hand_landmarks[9]

    clock_it_distance = distance(thumb_tip, index_tip)
    hand_size = distance(wrist, middle_base)

    ratio = clock_it_distance / hand_size

    return ratio < 0.25