
import cv2
import os

# Load input image
image = cv2.imread("input.jpg")

if image is None:
    print("Error: Image not found!")
    exit()

# Rotate image
rot90 = cv2.rotate(image, cv2.ROTATE_90_CLOCKWISE)
rot180 = cv2.rotate(image, cv2.ROTATE_180)
rot270 = cv2.rotate(image, cv2.ROTATE_90_COUNTERCLOCKWISE)

# Display images
cv2.imshow("Original Image", image)
cv2.imshow("Rotated 90", rot90)
cv2.imshow("Rotated 180", rot180)
cv2.imshow("Rotated 270", rot270)

cv2.waitKey(0)
cv2.destroyAllWindows()

# Create output folder
os.makedirs("output", exist_ok=True)

# Save images
cv2.imwrite("output/rotated_90.jpg", rot90)
cv2.imwrite("output/rotated_180.jpg", rot180)
cv2.imwrite("output/rotated_270.jpg", rot270)

print("Images rotated and saved successfully!")
