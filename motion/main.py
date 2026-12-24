# program libraries
import cv2
import pandas
from datetime import datetime

# background frame
first_frame = None
# active, inactive motion status
status_list = [None, None]
# timestamps list
times = []

# dataframe with 2 columns (start, end)
data = pandas.DataFrame(columns=["Start", "End"])

# open webcam for video capture
video = cv2.VideoCapture(0)

while True:
    # read frame
    check, frame = video.read()
    # prevent error if frames unable to being read properly
    if (not check or frame is None):
        break
    status = 0
    # gray background and blur to reduce image noise
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    gray = cv2.GaussianBlur(gray, (21, 21), 0)
    # check and save background frame
    if first_frame is None:
        first_frame = gray
        continue
    # difference between background and current frame
    frame_delta = cv2.absdiff(first_frame, gray)
    # convert difference value to white and black
    threshold_delta = cv2.threshold(frame_delta, 30, 255, cv2.THRESH_BINARY)[1]
    threshold_delta = cv2.dilate(threshold_delta, None, iterations=2)
    # find boundaries and return values
    (cnts, _) = cv2.findContours(threshold_delta.copy(), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    # iterate every boundary
    for contour in cnts:
        # ignore small area values
        if (cv2.contourArea(contour) < 1000):
            continue
        status = 1
        # get coordinate values
        (x, y, w, h) = cv2.boundingRect(contour)
        # convert to rectangle frame
        cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 3)
    # append to status list
    status_list.append(status)
    # keep recent values
    status_list = status_list[-2:]
    # check for motion start
    if (status_list[-1] == 1  and status_list[-2] == 0):
        times.append(datetime.now())
    # check for motion stop
    if (status_list[-1] == 0  and status_list[-2] == 1):
        times.append(datetime.now())
    # show video frame
    cv2.imshow("Frame", frame)
    # show gray image
    cv2.imshow("Capture", gray)
    # show pixel difference
    cv2.imshow("Delta", frame_delta)
    # show threshold for motion start and stop
    cv2.imshow("Threshold", threshold_delta)
    # refresh window
    key = cv2.waitKey(1)
    # exit loop when q pressed
    if (key == ord ("q")):
        break
# add both start and end time when q pressed
if (len(times) %2 != 0):
    times.append(datetime.now())
# iterate and add start and end times
rows = [{"Start": times[i], "End": times[i+1]} for i in range(0, len(times)-1, 2)]
# add data to dataframe
if rows:
    # prevent empty entires
    data = pandas.concat([data, pandas.DataFrame(rows)], ignore_index=True)

# save times to csv file
data.to_csv("capture_timing.csv")

# relase webcam resources
video.release()
# close all windows
cv2.destroyAllWindows()