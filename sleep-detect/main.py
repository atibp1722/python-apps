# camera library
import cv2
# sound play library
import pygame
# face detection library
import dlib
# opencv and dlib helper library
import imutils
# convert object into numpy arrays
from imutils import face_utils
# euclidean distance library
from scipy.spatial import distance

# intialize pygame library
pygame.init()
# get the alert sound
alert = pygame.mixer.Sound("warning_sound.wav")

 # function to calculate eye aspect ratio between eye opening and closing
def eyeAspectRatio(eye):
    # vertical distance between left eye top and bottom eyelids
    left_vertical = distance.euclidean(eye[1], eye[5])
    # vertical distance between right eye top and bottom eyelids
    right_vertical = distance.euclidean(eye[2], eye[4])
    # distance across eye corner
    horizontal = distace.euclidean(eye[0], eye[3])
    # calculating eye open with respect to eye width
    ratio = (left_vertical + right_vertical) / (2.0 * horizontal)
    return ratio

# range for eye considered to be closed
# frames needed to trigger sleepy
threshold = 0.25
frame_check = 20

# call dlib functions for face detection
detect = dlib.get_frontal_face_detector()
predict = dlib.shape_predictor("facialLandmarks.dat")

# index for left and right eye facial landmarks
(left_start, left_end) = face_utils.FACIAl_LANDMARKS_68_IDX["left_eye"]
(right_start, right_end) = face_utils.FACIAl_LANDMARKS_68_IDX["right_eye"]
# start webcam 
cap = cv2.VideoCapture(0)
flag = 0
print("Camera processing...")

# video loop
while True:
    # get frames from webcam
    ret, frame = cap.read()
    # stop if webcam read fails
    if not ret:
        break
    frame = imutils.resize(frame, width=450)
    # convert to grayscale and detect face
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    subjects = detect(gray, 0)
    # iterate face
    for subject in subjects:
        # predict facial landmarks
        shape = predict(gray, subject)
        # convert landmarks to numpy array
        shape = face_utils.shape_to_np(shape)
        # get coordinates for left and right eye
        left_eye = shape[left_start:left_end]
        right_eye = shape[right_start:right_end]
        # eye aspect ratio score for left and right eye
        left_earScore = eyeAspectRatio(left_eye)
        right_earScore = eyeAspectRatio(right_eye)
        # average score of left and right eye
        avg_earScore = (left_earScore + right_earScore) / 2.0 
        # get convex outline for left and right eye
        left_hull = cv2.convexHull(left_eye)
        right_hull = cv2.convexHull(right_eye)
        # draw contours on left and right eye
        cv2.drawContours(frame, [left_hull], -1, (0, 255, 0), 1)
        cv2.drawContours(frame, [right_hull], -1, (0, 255, 0), 1)
        # safe status message 
        cv2.putText(frame, "----------- SAFE -----------", (10, 325), cv2.FONT_HERSHEY_SIMPLEX, 0.75, (0, 255, 0), 2)
        # check whether eyes are closed
        if (avg_earScore < threshold):
            flag += 1
            print(flag)
            # check whether alert sound needs to be played
            if (flag >= frame_check):
                # draw contours for left and right eye
                cv2.drawContours(frame, [left_hull], -1, (0, 0, 255), 1)
                cv2.drawContours(frame, [right_hull], -1, (0, 0, 255), 1)
                # prevent sound on every warning frame
                if (not pygame.mixer.get_busy()):
                    alert.play()
                # warning status message
                cv2.putText(frame, "----------- DANGER -----------", (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.75, (0, 0, 255), 2)
                cv2.putText(frame, "----------- DANGER -----------", (10, 325), cv2.FONT_HERSHEY_SIMPLEX, 0.75, (0, 255, 0), 2)
                print("*** SLEEPY ***")
        else:
            alert.stop()
            flag = 0
    # display frame
    cv2.imshow("Frame", frame)
    key = cv2.waitKey(1) & 0xFF

    # check for q press to exit
    if (key == ord("q")):
        print("Closing camera...")
        break

# release all webcam resources
cap.release()
# close cv2 windows
cv2.destryAllWindows()