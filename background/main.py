#library for webcam capture
import cv2
import numpy as np
# library for http requests
import requests
# library for virtual webcam
import pyvirtualcam
from pyvirtualcam import PixelFormat
# library for segmentation
import mediapipe as mp
from mediapipe.tasks.python import BaseOptions, vision
# library for flag
import getopt
# library for signal handling
from signal import signal, SIGINT
# libray for cli exit
from sys import argv, exit

# standard dimensions
height = 720
width = 1280
# mask used across frames
rem_mask = None
# no. of frames elapsed
rem = 0
# no. of frames before refreshing
mask_frames = 1
# create segment for frame
segmenter = vision.ImageSegmenter.create_from_options(vision.ImageSegmenterOptions(base_options=BaseOptions(model_asset_path="selfie_segmenter.tflite"), output_confidence_masks=True))

# function to load image as background
def loadBackgroundImage(width, height):
    # get image and set dimensions
    img = cv2.imread("background.jpg")
    if img is None:
        # array of zeros if image load fails
        return np.zeros((height, width, 3), dtype=np.uint8)
    return cv2.resize(img, (width, height))

# function for key press handler
def handler(signal_recieved, frame):
    global height, width, background
    # reload background image on key press
    background = loadBackgroundImage(width, height)
    print("Background image reloaded...")

# function to send frame and process it
def getMask(frame, sf, bodypic_url="http://127.0.0.1:9000"):
    # cv2.imshow("FrameinMask", frame)
    # cv2.waitKey(10)
    # resize frame using scale factor value
    frame = cv2.resize(frame, (0, 0), fx=sf, fy=sf)
    # get mask from mediapipe
    result = segmenter.segment(mp.Image(image_format=mp.ImageFormat.SRGB, data=cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)))
    mask = (result.confidence_masks[0].numpy_view() > 0.5).astype(np.uint8)
    # resize to original frame size using nearest neighbor interpolation
    mask = cv2.resize(mask, (width, height), interpolation=cv2.INTER_NEAREST)
    # expand mask edges
    mask = cv2.dilate(mask, np.ones((15, 15), np.uint8), iterations=1)
    # soften edges
    mask = cv2.blur(mask.astype(np.float32), (50, 50))
    cv2.imshow("MASK", mask)
    cv2.waitKey(10)
    # reutn processed mask with soften edges
    return mask

# function to get frame and put it to background
def getFrame(cap, img, sf):
    global rem_mask, rem, mask_frames
    # get webcam frame
    ret, frame = cap.read()
    if not ret or frame is None:
        return img.copy()
    print("Mask frame" + str(mask_frames))
    mask = None
    # get new mask
    if rem_mask is None:
        rem = 0
        # keep trying for new mask 
        while mask is None:
            try:
                mask = getMask(frame, sf)
                # get new mask
                rem_mask = mask
            except Exception as e:
                print("Mask request failed, trying again...", repr(e))
                # reuse last avialable frame if exist
                if rem_mask is not None:
                    mask = rem_mask
                # else return frame 
                else:
                    return frame
    # mask already exists
    else:
        mask = rem_mask
        rem += 1
        # mask frames limit exceeded
        if rem > mask_frames:
            rem_mask = None
        # print(rem)
    if mask is None:
        return frame
    # normalizing mask for safe frame adding
    normal_mask = mask / 255.0 if np.max(mask) > 1.0 else mask
    # background and foreground using mask 
    for c in range(frame.shape[2]):
        # prevent clipping
        frame[:, :, c] = frame[:, :, c].astype(np.float32) * normal_mask + img[:, :, c] * (1 - normal_mask)
    return frame

# main program function
def main():
    global height, width, mask_frames, background
    # default background
    backgroundType = "image"
    try:
        # get and read cli options
        opts, args = getopt.getopt(argv[1:], "htm:", ["type=", "mask_frames="])
    # flag error occurred
    except getopt.GetoptError:
        print("python main.py [-t <image|video>] [-m <numberFramesBeforeUpdateMask>]")
        exit(2)
    # iterate all flags
    for opt, arg in opts:
        # user wants help
        if opt == "-h":
            # show help and exit
            print("python main.py [-t <image|video>] [-m <numberFramesBeforeUpdateMask>]")
            exit()
        # user want to switch background type
        elif opt in ("-t", "--type"):
            backgroundType = arg
        # user want to update mask frame
        elif opt in ("-m", "--mask_frames"):
            mask_frames = int(arg)
    print(backgroundType)
    # open  webcam
    cap = cv2.VideoCapture(0)
    # open custom video
    self_video = cv2.VideoCapture("background.mp4")
    # frame height and width
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, height)
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, width)
    cap.set(cv2.CAP_PROP_FPS, 30)
    # height and width from webcam
    height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    # scale factor value
    sf = 0.5
    # load static background
    background = loadBackgroundImage(width, height)
    # signal handler for key press events
    signal(SIGINT, handler)
    print("Webcam running...")
    print("Press CTRL+\\ to exit")
    print("Press CTRL+C to reload background")
    try:
        # use virtual webcam
        with pyvirtualcam.Camera(width=width, height=height, fps=30, fmt=PixelFormat.BGR, backend="obs") as fake_cam:
            print(f"Using {fake_cam.device}...")
            # continuing loop
            while True:
                if backgroundType == "video":
                    # read next video frame
                    ret, background2 = self_video.read()
                    if ret:
                        # resize video frame
                        background2 = cv2.resize(background2, (width, height))
                        background2Prev = background
                    else:
                        # rewind video frame
                        self_video.set(cv2.CAP_PROP_POS_FRAMES, 0)
                        # condition to set default background if video read fails
                        background2 = background2Prev if "background2Prev" in locals() else background
                    background = background2
                if cv2.waitKey(1) & 0xFF == ord("q"):
                    break
                # show active background 
                # cv2.imshow("BackgroundImage", background)
                # cv2.waitKey(1)
                # put webcam frame in background
                frame = getFrame(cap, background, sf)
                # convert to rgb for virtual webcam
                # fake_cam_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
                cv2.imshow("Post", frame)
                # add final frame to video
                fake_cam.send(frame)
                fake_cam.sleep_until_next_frame()
    # release all webcam resources
    finally:
        cap.release()
        self_video.release()
        cv2.destroyAllWindows()

if __name__ == "__main__":
    main()