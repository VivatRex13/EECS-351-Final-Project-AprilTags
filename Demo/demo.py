import numpy as np
import matplotlib.pyplot as plt

from skimage.io import imread
from skimage.restoration import wiener
from skimage.restoration import richardson_lucy
from pupil_apriltags import Detector
from file_eval import eval_image
import os

# Define Parameters
HERE = os.path.dirname(os.path.abspath(__file__)) + '/'
folder = HERE
comp_image = 'diagonal_32pixel_demo.png'
ref = imread(folder + 'diagonal_0pixel_demo.png', as_gray=True)
blur_type = 'diagonal'                   # 'horizontal', 'vertical', or 'diagonal'
motion_pixels = 32
sigma = 5                                # Noise stddev
K = 0.005                                # Wiener SNR
iterations = 20                          # Richardson-Lucy iterations

# Helper Functions
def deblur_image(img, motion_pixels, sigma, K):
    # adding noise to the image 
    rng = np.random.default_rng(0)
    img_n = np.clip(img + rng.normal(0, sigma, img.shape), 0, 255).astype(np.float32)

    # Define Kernel for Wiener Deconvolution
    blurred_pixels = motion_pixels + 1


    if blur_type == 'horizontal':
        kernel = np.ones((1, blurred_pixels), dtype=np.float32) / blurred_pixels
    elif blur_type == 'vertical':
        kernel = np.ones((blurred_pixels, 1), dtype=np.float32) / blurred_pixels
    elif blur_type == 'diagonal':
        kernel = np.eye(blurred_pixels, dtype=np.float32) / blurred_pixels

    # Wiener Deconvolution
    pad = motion_pixels     # pad image to remove edge effects of the deconvolution
    img_pad = np.pad(img_n /255.0, pad, mode='constant', constant_values=1.0)
    reg = np.zeros((3, 3))
    reg[1, 1] = 1
    restoredW = wiener(img_pad, kernel, balance=K, reg=reg, clip=False)
    restoredW = restoredW[pad:-pad, pad:-pad] * 255.0
    restoredW = np.nan_to_num(restoredW, nan=255.0)            # NaN -> white (background)
    restoredW = np.clip(restoredW, 0, 255).astype(np.uint8)

    psnr_b, ssim_b = eval_image(ref, img_n)
    psnr_r, ssim_r = eval_image(ref, restoredW.astype(np.float32))

    # Richardson-Lucy Deconvolution
    pad = motion_pixels     # pad image to remove edge effects of the deconvolution
    img_pad = np.pad(img_n /255.0, pad, mode='constant', constant_values=1.0)
    restoredRL = richardson_lucy(img_pad, kernel, num_iter=iterations, clip=False)
    restoredRL = restoredRL[pad:-pad, pad:-pad] * 255.0

    restoredRL = np.nan_to_num(restoredRL, nan=255.0)            # NaN -> white (background)
    restoredRL = np.clip(restoredRL, 0, 255).astype(np.uint8)

    psnr_rl, ssim_rl = eval_image(ref, restoredRL.astype(np.float32))

    return restoredW, restoredRL, img_n, psnr_b, ssim_b, psnr_r, ssim_r, psnr_rl, ssim_rl


def detect_apriltag_center(detector, image, tag_id):
    tags = detector.detect(image.astype(np.uint8))
    for tag in tags:
        if tag.tag_id == tag_id:
            return tag.center
    return None


def position_error(detected_center, true_center):
    if detected_center is None:
        return None
    dx = detected_center[0] - true_center[0]
    dy = detected_center[1] - true_center[1]
    return np.sqrt(dx**2 + dy**2)

img = imread(folder + comp_image, as_gray=True).astype(np.float32)

if img.max() <= 1:
    img = img * 255

if ref.max() <= 1:
    ref = ref * 255

# detect the AprilTag center from sharp reference image
detector = Detector(families='tag36h11')
reference_tags = detector.detect(ref.astype(np.uint8))

true_tag = reference_tags[0]
tag_id = true_tag.tag_id
true_center = true_tag.center

# PLOTS (both the images and the graphs)
restoredW, restoredRL, img_n, psnr_b, ssim_b, psnr_w, ssim_w, psnr_rl, ssim_rl = deblur_image(img, motion_pixels, sigma, K)

center_b = detect_apriltag_center(detector, img_n, tag_id)
center_w = detect_apriltag_center(detector, restoredW, tag_id)
center_rl = detect_apriltag_center(detector, restoredRL, tag_id)
error_b = position_error(center_b, true_center)
error_w = position_error(center_w, true_center)
error_rl = position_error(center_rl, true_center)

print('Blurred Detected:', center_b)
print('Wiener Detected:', center_w)
print('Richardson-Lucy Detected:', center_rl)
print('Blurred PositionError:', error_b)
print('Wiener PositionError:', error_w)
print('Richardson-Lucy PositionError:', error_rl)

fig, ax = plt.subplots(1, 4, figsize=(16, 5), num=1)

ax[0].imshow(ref, cmap='gray', vmin=0, vmax=255)
ax[0].set_title('Original')

ax[1].imshow(img_n, cmap='gray', vmin=0, vmax=255)
ax[1].set_title(f'Blurred\nPSNR: {psnr_b:.2f} dB\nSSIM: {ssim_b:.4f}')

ax[2].imshow(restoredW, cmap='gray', vmin=0, vmax=255)
ax[2].set_title(f'Wiener Restored\nPSNR: {psnr_w:.2f} dB\nSSIM: {ssim_w:.4f}')

ax[3].imshow(restoredRL, cmap='gray', vmin=0, vmax=255)
ax[3].set_title(f'Richardson-Lucy Restored\nPSNR: {psnr_rl:.2f} dB\nSSIM: {ssim_rl:.4f}')

for a in ax:
    a.axis('off')

plt.tight_layout()
plt.show()