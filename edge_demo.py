import cv2
import matplotlib.pyplot as plt

img = cv2.imread("cricket_ball_data/test/images/000001.jpg")
img = cv2.resize(img, (640, 640))

gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# Canny edges
edges = cv2.Canny(gray, 100, 200)

plt.figure(figsize=(8,4))
plt.subplot(1,2,1); plt.title("Original"); plt.imshow(cv2.cvtColor(img, cv2.COLOR_BGR2RGB))
plt.subplot(1,2,2); plt.title("Canny Edges"); plt.imshow(edges, cmap='gray')
plt.show()