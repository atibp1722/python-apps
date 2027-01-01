# program libraries
import cv2
import numpy as np
import time
from datetime import datetime
from pathlib import Path

# ui components
window = "VINTAGE/RETRO CAMERA FILTERS"
# window dimension
w_height = 540
w_width = 760
# button dimension
button_w = w_width // 5
button_h = 42
save_h = 50

# random value for grain
rng = np.random.default_rng()

# function to adjust color highlight 
# get white color and appy bgr gamma
def toneCurve(img, black=0, white=255, gamma=(1.0, 1.0, 1.0)):
    # normalize value to range (0, 1)
    x = np.arange(256) / 255.0
    # create lookup table and apply gamma 
    lut = np.stack([black + (white - black) * x ** g for g in gamma], axis=1)
    # map pixel to lookup table
    return cv2.LUT(img, lut.astype(np.uint8).reshape(256, 1, 3))

# function to adjust intensity using grayscale
def saturate(img, amt):
    # convert bgr to gray and back to bgr for saturation
    gray = cv2.cvtColor(cv2.cvtColor(img, cv2.COLOR_BGR2GRAY), cv2.COLOR_GRAY2BGR)
    # return with added saturation value depending on pixel
    return cv2.addWeighted(img, amt, gray, 1 - amt, 0)

# function to adjust edges
def vignette(img, strength=0.5):
    # image dimensions
    height, width = img.shape[:2]
    # x, y 1D coordinates
    y, x = np.ogrid[-1:1:height * 1j, -1:1:width * 1j]
    # get squared distance from center and subtract distance towards edges
    mask = 1 - strength * np.clip((x * x + y * y) / 2, 0, 1)
    return (img * mask[..., None].astype(np.float32)).astype(np.uint8)

# function adjust noise effect on image
def grain(img, amt=10):
    # normally distributed noise curve at 0
    noise = rng.normal(0, amt, img.shape[:2]).astype(np.float32)
    # add noise value to pixels
    return np.clip(img + noise[..., None], 0, 255).astype(np.uint8)

# function to put text on image
def stampImage(img, text, pos, color, scale=0.8):
    # make text readable and put text on image
    cv2.putText(img, text, pos, cv2.FONT_HERSHEY_SIMPLEX, scale, (0, 0, 0), 4, cv2.LINE_AA)
    cv2.putText(img, text, pos, cv2.FONT_HERSHEY_SIMPLEX, scale, color, 2, cv2.LINE_AA)

# function to prevent overwriting
def originalImage(img):
    return img.copy()

# function for polaroid photo
def polaroidFilter(img):
    # image dimensions
    height, width = img.shape[:2]
    side = min(height, width)
    # offset for vertical and horizontal crop
    top = (height - side) // 2
    left = (width - side) // 2 
    # resize to (600, 600) size
    photo = cv2.resize(img[top : top + side, left: left + side], (600, 600))
    # add blur effect
    photo = cv2.GaussianBlur(photo, (3, 3), 0)
    # saturate colors
    photo = saturate(photo, 0.82)
    # add black and white tone to the picture
    photo = toneCurve(photo, black=28, white=240, gamma=(1.05, 0.90, 0.85))
    # add grain in picure
    photo = grain(vignette(photo, 0.35), 6)
    # polaroid canvas and put picture n canvas
    card = np.full((790, 660, 3), (233, 242, 246), np.uint8)
    card[35 : 635, 30 : 630] = photo
    # rectangle border and text
    cv2.rectangle(card, (29, 34), (630, 635), (185, 195, 200), 1)
    text = datetime.now().strftime("%d %b %Y")
    font = cv2.FONT_HERSHEY_SIMPLEX
    # put text in polaroid picture
    (text_width, text_height), _ = cv2.getTextSize(text, font, 1.6, 2)
    cv2.putText(card, text, ((660 - text_width) // 2, 712 + text_height // 2), font, 1.6, (60, 45, 40), 2, cv2.LINE_AA)
    return card

# function for sepia color filter
def sepiaFilter(img):
    # color matrix for sepia effect
    matrix = np.array([[0.131, 0.534, 0.272],
                       [0.168, 0.686, 0.349],
                       [0.189, 0.769, 0.393]], np.float32)
    # apply color matrix
    return grain(vignette(cv2.transform(img, matrix), 0.5), 8)

# function for 70s filter
def seventiesFilter(img):
    # saturate picture
    out = saturate(img, 0.9)
    # 70s black and white tone
    out = toneCurve(out, black=35, white=238, gamma=(1.3, 1.0, 0.8))
    # add grain to image
    return grain(vignette(out, 0.3), 9)

# function for neo noir filter
def noirFilter(img):
    # convert to gray
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    # boost highlights of grayscale
    gray = cv2.createCLAHE(clipLimit=2.5, tileGridSize=(8, 8)).apply(gray)
    # convert gray to bgr
    out = cv2.cvtColor(gray, cv2.COLOR_GRAY2BGR)
    return grain(vignette(out, 0.7), 14)

# function to add vhs filter
def vhsFilter(img):
    # vhs tape effect
    out = cv2.GaussianBlur(img, (5, 1), 0)
    # split to blue, green and red color channels
    b, g, r = cv2.split(out)
    # shift colors 
    out = cv2.merge([np.roll(b, -4, axis=1), g, np.roll(r, 4, axis=1)])
    h = out.shape[0]
    band = int(time.time() * 90) % h 
    # adding vhs tape delay effect
    for y in range(band, min(band + 18, h)):
        out[y] = np.roll(out[y], int(rng.integers(-12, 13)), axis=0)
    # effect on every third line
    out[::3] = (out[::3] * 0.75).astype(np.uint8)
    out = grain(toneCurve(out, black=20, white=230), 12)
    # add vhs stamps on image
    stampImage(out, "PLAY", (24, 40), (255, 255, 255))
    stampImage(out, datetime.now().strftime("%b. %d %Y %H:%M").upper(), (24, h - 24), (255, 255, 255), 0.7)
    return out

# function for dispposable camera filter
def disposableCameraFilter(img):
    # disposable camera tone
    out = toneCurve(img, black=18, white=250, gamma=(1.1, 0.95, 0.85))
    # image dimensions
    height, width = out.shape[:2]
    # add warm light effect
    fall = np.clip((np.linspace(0, 1, width) - 0.6) / 0.4, 0, 1) ** 2
    # warm orange light leak effect
    leak = fall[None, :, None] * np.array([20, 90, 190])
    out = (255 - (255 - out) * (1 - leak / 255)).astype(np.uint8)
    # add grain to image along with orange leak
    out = grain(vignette(out, 0.45), 10)
    stampImage(out, datetime.now().strftime("%y %m %d"), (width - 190, height - 28), (0, 140, 255))
    return out

# function for gameboy filter
def gameboyFilter(img):
    # image dimensions
    height, width = img.shape[:2]
    # get blocks for pixel like effect
    small = cv2.resize(cv2.cvtColor(img, cv2.COLOR_BGR2GRAY), (160, 160 * height // width), interpolation=cv2.INTER_AREA)
    small = cv2.equalizeHist(small)
    # bayer ordered 4x4 matrix
    bayer = np.array([[0, 8, 2, 10], [12, 4, 14, 6], 
                      [3, 11, 1, 9], [15, 7, 3, 15]]) / 16.0 - 0.5
    s_height, s_width = small.shape
    # tile matrix across image blocks
    dither = np.tile(bayer, (s_height // 4 + 1, s_width // 4 + 1))[:s_height, :s_width]
    levels = np.clip(small / 255.0 * 3 + dither, 0, 3).round().astype(int)
    # gameboy color palette matrix
    palette = np.array([[15, 56, 15], [48, 98, 48], 
                        [15, 172, 139], [15, 188, 155]], np.uint8)
    # map to color palette with nearest neighbor pixel
    return cv2.resize(palette[levels], (width, height), interpolation=cv2.INTER_NEAREST)

# function for ctr display filter
def crtDisplayFilter(img):
    # image dimensions
    height, width = img.shape[:2]
    # x and y pixel coordinates
    y, x = np.indices((height, width), np.float32)
    # normalize pixels to height and width
    nx = x / width * 2 - 1 
    ny = y / height * 2 - 1
    # add crt like bulge effect to image
    warp = 1 + 0.08 * (nx * nx + ny * ny)
    # remap with bulge effect
    out = cv2.remap(img, (nx * warp + 1) * width / 2, (ny * warp + 1) * height / 2, cv2.INTER_LINEAR)
    # add slight blur to image
    glow = cv2.GaussianBlur(out, (0, 0), 6)
    out = cv2.addWeighted(out, 0.95, glow, 0.35, 0)
    # add crt display line effect on every third image line
    out[::3] = (out[::3] * 0.55).astype(np.uint8)
    return vignette(out, 0.5)

# function to add fish eye filter
def fishEyeFilter(img):
    # image dimensions
    height, width = img.shape[:2]
    # y, x pixel coordinates
    y, x = np.indices((height, width), np.float32)
    # normalize coordinates
    nx = x / width * 2 - 1
    ny = y / height * 2 - 1
    # distance from image center
    r = np.sqrt(nx * nx + ny * ny)
    # add fish eye curve like effect
    scale = 1 + 0.35 * (r * r)
    # redraw image with fisheye effect
    out = cv2.remap(img, (nx * scale + 1) * width / 2, (ny * scale + 1) * height / 2, cv2.INTER_LINEAR)
    return vignette(out, 0.35)

# mapping filters to their respctive function for buttons
filters = [("Polaroid", polaroidFilter), ("Sepia", sepiaFilter), ("70s Era", seventiesFilter),
           ("Neo-Noir", noirFilter), ("VHS Tape", vhsFilter), ("Disposable Camera", disposableCameraFilter),
           ("Gameboy", gameboyFilter), ("CRT Display", crtDisplayFilter), ("Fisheye Filter", fishEyeFilter),  
           ("OG", originalImage)
        ]

# class for single camera instance
class RetroCam:
    # initialize constructor with save params
    def __init__(self):
        self.selected = 0
        self.save_request = False
        self.saved_until = 0.0
    # method for saving photo in folder
    def save(self, photo):
        # save folder 
        # create new if not yet exist
        folder = Path("saved-photos")
        folder.mkdir(exist_ok=True)
        # name for saved photo
        path = folder / f"saved_{datetime.now():%Y%m%d_%H%M%S_%f}.png"
        cv2.imwrite(str(path), photo)
        print(f"Photo saved at {path.resolve()}")
    # method to create program window
    def createWindow(self, photo):
        # button rows
        rows = (len(filters) + 4) // 5
        # save button coordinates
        save_top = w_height + rows * button_h
        # display canvas
        ui = np.full((save_top + save_h, w_width, 3), 30, np.uint8)
        # get photo and put inside window to scale
        height, width = photo.shape[:2]
        scale = min(w_width / width, w_height / height)
        # scaled image dimensions
        nw = int(width * scale)
        nh = int(height * scale)
        # center scaled photo
        x = (w_width - nw) // 2
        y = (w_height - nh) // 2
        # put photo inside canvas
        ui[y : y + nh, x : x + nw] = cv2.resize(photo, (nw, nh))
        # iterate each filter
        for i, (name, _) in enumerate(filters):
            # button coordinates
            bx, by = (i % 5) * button_w, w_height + (i // 5) * button_h
            # highlighted selected filter
            fill = (40, 140, 230) if i == self.selected else (65, 60, 58)
            # draw buttons and put text inside
            cv2.rectangle(ui, (bx + 3, by + 3), (bx + button_w - 3, by + button_h - 3), fill, -1)
            cv2.putText(ui, name, (bx + 14, by + 27), cv2.FONT_HERSHEY_SIMPLEX, 0.55, (255, 255, 255), 1, cv2.LINE_AA)
        # create save button at bottom
        cv2.rectangle(ui, (3, save_top + 3), (w_width - 3, save_top + save_h - 3), (60, 150, 60), -1)
        # center button
        label = "Picture Saved" if time.time() < self.saved_until else "Save Picture"
        (tw, _), _ = cv2.getTextSize(label, cv2.FONT_HERSHEY_SIMPLEX, 0.8, 2)
        cv2.putText(ui, label, ((w_width - tw) // 2, save_top + 34), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 255, 255), 2, cv2.LINE_AA)
        return ui
    # method for mouse click events
    def mouseClick(self, event, x, y, flags, param):
        # ignore clicks
        if event != cv2.EVENT_LBUTTONDOWN or y < w_height:
            return
        # save button clicked
        rows = (len(filters) + 4) // 5
        if y >= w_height + rows * button_h:
            self.save_request = True
        else:
            # convert click to get index of pixel
            # get row and column
            i = ((y - w_height) // button_h) * 5 + min(x // button_w, 4)
            # update filter
            if i < len(filters):
                self.selected  = i
    # main program method
    def main(self):
        # open device webcam
        cap = cv2.VideoCapture(0)
        # check webcam status
        if not cap.isOpened():
            raise systemExit("Sorry, cannot open camera...")
        # webcam height and width dimension
        cap.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
        cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)
        # fit canvas iside window
        cv2.namedWindow(window, cv2.WINDOW_AUTOSIZE)
        # mouse click method add to window
        cv2.setMouseCallback(window, self.mouseClick)
        # keep camera running
        while True:
            # read frame from webcam
            ok, frame = cap.read()
            # check frame read status
            if not ok:
                break
            # flip webcam capture
            mirrored = cv2.flip(frame, 1)
            # apply filter to webcam capture 
            photo = filters[self.selected][1](mirrored)
            # save photo triggered
            if self.save_request:
                self.save_request = False
                self.save(photo)
                self.saved_until = time.time() + 1.5
            # display window
            cv2.imshow(window, self.createWindow(photo))
            cv2.waitKey(1)
            # exit event triggered
            if cv2.getWindowProperty(window, cv2.WND_PROP_VISIBLE) < 1:
                break
        # release webcam resources
        cap.release()
        # close cv2 windows
        cv2.destroyAllWindows()

if __name__ == "__main__":
    RetroCam().main()