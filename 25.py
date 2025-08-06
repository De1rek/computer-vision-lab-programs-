def recognize_watch(image_path, template_path):
    import cv2

    img = cv2.imread(image_path, 0)
    template = cv2.imread(template_path, 0)

    orb = cv2.ORB_create()
    kp1, des1 = orb.detectAndCompute(template, None)
    kp2, des2 = orb.detectAndCompute(img, None)

    bf = cv2.BFMatcher(cv2.NORM_HAMMING, crossCheck=True)
    matches = bf.match(des1, des2)
    matches = sorted(matches, key=lambda x: x.distance)

    result = cv2.drawMatches(template, kp1, img, kp2, matches[:10], None, flags=2)
    return result
