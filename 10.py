import cv2

image = cv2.imread("C:/Users/deric/ITA0503/IMAGE/download.jpg")
if image is None:
    print("Error: Image not found.")
else:
    rotated = cv2.rotate(image, cv2.ROTATE_90_CLOCKWISE)
    cv2.imshow("Original", image)
    cv2.imshow("Rotated 90°", rotated)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
