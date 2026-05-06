import cv2
import matplotlib.pyplot as plt

img = cv2.imread("cricket_ball_data/train/images/000001.jpg")

# flip
flip = cv2.flip(img, 1)

# brightness change
bright = cv2.convertScaleAbs(img, alpha=1.2, beta=30)

# blur
blur = cv2.GaussianBlur(img, (5,5), 0)

plt.figure(figsize=(10,6))
plt.subplot(2,2,1); plt.title("Original"); plt.imshow(cv2.cvtColor(img, cv2.COLOR_BGR2RGB))
plt.subplot(2,2,2); plt.title("Flip"); plt.imshow(cv2.cvtColor(flip, cv2.COLOR_BGR2RGB))
plt.subplot(2,2,3); plt.title("Bright"); plt.imshow(cv2.cvtColor(bright, cv2.COLOR_BGR2RGB))
plt.subplot(2,2,4); plt.title("Blur"); plt.imshow(cv2.cvtColor(blur, cv2.COLOR_BGR2RGB))
plt.show()