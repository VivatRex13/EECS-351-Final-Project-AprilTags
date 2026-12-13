EECS 351 Final Project - AprilTag Deblurring

Team Members
- Armand Azimi-Sadjadi
- Daniel Okoye
- Anthony Trovato
- Henry Westphal

Webstie Link: https://sites.google.com/umich.edu/apriltagdeblurring?usp=sharing

Project Overview - 
In this project, our intent was to take images of synthetic and real AprilTags in different orientations and with different magnitudes of blurring, so that we could investigate different ways to restore AprilTag images affected by linear blur, rotational blur, and noise. With these results, wo would evaluate how each method preformed under the different conditions and to determine what isthe most effective way of improving the image quality, detection rate, and position accuracy while also taking into consideration the computation time.

Restoration Methods
Methods explored
- Wiener deconvolution
- Richardson-Lucy deconvolution

Evaluation metrics
- Peak Signal-to-Noise Ratio (PSNR)
- Structural Similarity Index (SSIM)
- AprilTag detection rate
- AprilTag position error
- Computation time

Code Descriptions
Synthetic Image Generation
- BlurAprilTags.m 
  - Generate synthetically blurred AprilTag images with various amounts of blur and blur directions such as horizontal, vertical, diagonal, opposite diagonal, and rotational blur

- synthetic_img_deblurring.py
  - Estimate the blur length and angle of synthetically blurred images and perform the Wiener and Richardson-Lucy 
deconvolution

- linear_motion_comparison.py
 - Compares both the Wiener and Richardson-Lucy deconvolution methods with varying amounts of noise with PSNR, SSIM, and the position error

- detection_rate_with_noise.py
  -Evaluated the detection rates of AprilTags through varying motion blur lengths, directions, and levels of noise

- real_img_deblur.py
  - Automates a search for deblurring parameters with real AprilTag images and compares each method based on successful AprilTag detection 

Rotational Motion Deblurring
...

Software Requirements
- MATLAB with Image Processing Toolbox
- Python 3
- NumPy
- OpenCV
- Matplotlib
- scikit-image
- pupil-apriltags











