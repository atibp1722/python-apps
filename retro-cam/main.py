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
    y, x = np.orgid[-1:1:height * 1j, -1:1:width * 1j]
    # get squared distance from center and subtract distance towards edges
    mask = 1 - strength * np.clip((x * x + y * y) / 2, 0, 1)
    return (img * mask[..., None].astype(np.float32)).astype(uint8)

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
    gray = cv2.createCLAHE(clipLimit=2.5, titleGridSize=(8, 8), apply(gray))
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
    dither = np.tile(bayer, (s_height // 4 + 1, s_width // 4 + 1)).[:s_height, :s_width]
    levels = np.clip(small / 255.0 * 3 + dither, 0, 3).round().astype(int)
    # gameboy color palette matrix
    palette = np.array([[15, 56, 15], [48, 98, 48], 
                        [15, 172, 139], [15, 188, 155]], np.unit8)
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

# mapping filters to their respctive fucntions to create buttons
filters = [("Polaroid", polaroidFilter), ("Sepia", sepiaFilter), ("70s Era", seventiesFilter),
           ("Neo-Noir", noirFilter), ("VHS Tape", vhsFilter), ("Disposable Camera", disposableCameraFilter),
           ("Gameboy"m gameboyFilter), ("CRT Display", crtDisplayFilter), ("OG", originalImage)
        ]

