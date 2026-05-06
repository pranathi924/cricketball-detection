import cv2
import matplotlib.pyplot as plt

# load image
img = cv2.imread("cricket_ball_data/test/images/000001.jpg")

# resize
resized = cv2.resize(img, (640, 640))

# grayscale
gray = cv2.cvtColor(resized, cv2.COLOR_BGR2GRAY)

# histogram equalization (helps small ball visibility)
equalized = cv2.equalizeHist(gray)

# show
plt.figure(figsize=(10,4))
plt.subplot(1,3,1); plt.title("Original"); plt.imshow(cv2.cvtColor(img, cv2.COLOR_BGR2RGB))
plt.subplot(1,3,2); plt.title("Gray"); plt.imshow(gray, cmap='gray')
plt.subplot(1,3,3); plt.title("Equalized"); plt.imshow(equalized, cmap='gray')
plt.show()