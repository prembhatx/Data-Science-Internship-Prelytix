# flipping, cropping, brightening and thresholding a fake grayscale image
import numpy as np

np.random.seed(2)
img = np.random.randint(0, 256, (100, 100)).astype(np.uint8)

# flip left-right and up-down
fh = img[:, ::-1]
fv = img[::-1, :]
print("flipped:", fh.shape, fv.shape)

# center 40x40 crop
crop = img[30:70, 30:70]
print("crop:", crop.shape)

# uint8 overflows past 255 if we add directly
bad = img + np.uint8(20)
print("wrapped darker pixels:", np.sum(bad < img))

# convert to int16 first then clip 0..255
bright = np.clip(img.astype(np.int16) + 20, 0, 255).astype(np.uint8)
print("max pixel:", bright.max())

# threshold at 128
bw = np.where(img > 128, 255, 0).astype(np.uint8)
print("white pixels:", np.sum(bw == 255))
