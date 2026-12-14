EECS 351 Final Project - AprilTag Deblurring

Team Members
- Armand Azimi-Sadjadi
- Daniel Okoye
- Anthony Trovato
- Henry Westphal

Website Link: https://sites.google.com/umich.edu/apriltagdeblurring?usp=sharing

Virtual Environment:
Run commands
python3 -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt

Project Overview - 
In this project, our intent was to take images of synthetic and real AprilTags in different orientations and with different magnitudes of blurring, so that we could investigate different ways to restore AprilTag images affected by linear blur, rotational blur, and noise. With these results, wo would evaluate how each method preformed under the different conditions and to determine what isthe most effective way of improving the image quality, detection rate, and position accuracy while also taking into consideration the computation time.

Demo Instructions
- The Demo folder has a demonstration of the Wiener and Richardson-Lucy deconvolution on a synthetically blurred AprilTag
- To run, install the required Python libraries:
    pip install numpy matplotlib scikit-image pupil-apriltags

- Next, from the project main folder, run 
    python Demo/demo.py

- There are already default parameters set as follows
    - Blur direction: Diagonal
    - Motion blur length: 32 pixels
    - Noise stdev: 5
    - Wiener constant (K): 0.005
    - Richardson-Lucy iterations: 20

- The noise stdev, K, and iteration count can be changed at the top of demo.py

- When the program runs, it will display a comparison of the original, blurred, Wiener restored, and Richardson-Lucy restored images, along with their performance metrics. 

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
  - Estimate the blur length and angle of synthetically blurred images and perform the Wiener and Richardson-Lucy deconvolution

- linear_motion_comparison.py
 - Compares both the Wiener and Richardson-Lucy deconvolution methods with varying amounts of noise with PSNR, SSIM, and the position error

- detection_rate_with_noise.py
  -Evaluated the detection rates of AprilTags through varying motion blur lengths, directions, and levels of noise

- real_img_deblur.py
  - Automates a search for deblurring parameters with real AprilTag images and compares each method based on successful AprilTag detection 

Rotational Motion Deblurring
- deblurring_rot_comparison.py
  - Converts the rotationally blurred image (DataSet/roll_024deg.png) to polar coordinates, where rotational blur becomes linear blur along the angle axis, then compares Wiener and Richardson-Lucy deconvolution across increasing noise levels using PSNR, SSIM, AprilTag detection, angle error, and computation time

- graph_rot_data.py
  - Plots the results of deblurring_rot_comparison.py to show how each method performs as noise increases

- center_estimation.py
  - Estimates the unknown center of rotation without using the sharp reference image by searching candidate centers and choosing the one whose restoration best reproduces the blurred image, then compares restoration quality using the image center, the estimated center, and the true center

- center_sweep.py
  - Tests how reliable the center estimate is across different sweep angles, noise levels, and true center positions, reporting the center error and the PSNR lost compared to using the true center

- sweep_estimation.py
  - Estimates the unknown sweep angle (blur magnitude) from the angular frequency spectrum of the blurred image, first with the center known and then with both the center and sweep angle unknown

- file_eval.py
  - Uses skimage and pupil_apriltags to find the PSNR and SSIM of rotationally blurred AprilTags using the calculated location of the corners of the AprilTag

- graph_data_wiener.py
  - Uses file_eval functions to find the accuracy of a given set of blurred images given an input CSV file with the information in the following format:
    - Noise Sigma, PSNR Blurred, SSIM Blurred, PSNR Restored, SSIM Restored, Angle Error Blurred, Angle Error Restored

-deblurring_linear_manual_fft.py
    -wiener deconvolution using known center (239.5,239.5) with a manual fft

-graph_linear_data.py
 graphing deconvolution results for manual fft deblur

- Results for all rotational scripts are saved in Results/Rotational/

Software Requirements
- MATLAB with Image Processing Toolbox
- Python 3
- NumPy
- OpenCV
- Matplotlib
- scikit-image
- pupil-apriltags
