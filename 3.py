import cv2
image = cv2.imread("C:/Users/deric/ITA0503/image/download.jpg")
if image is None:
    print("Error: Image not found or path is incorrect.")
else:
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    edges = cv2.Canny(gray, 100, 200)
    cv2.imshow("Original Image", image)
    cv2.imshow("Edge Outline", edges)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
