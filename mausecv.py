import cv2

cap = cv2.VideoCapture("road.mp4")

cicles = []

def mauseClick(event, x, y, flags, params):
    if event == cv2.EVENT_LBUTTONDOWN:
        cicles.append((x, y))

cv2.namedWindow("ClickToLoc")
cv2.setMouseCallback("ClickToLoc", mauseClick)

while True:
    _, frame = cap.read()
    #frame = cv2.resize(frame, (1920, 1080)) #Frame'nin boyutunu değiştirmek istersen.

    for center in cicles:
        cv2.circle(frame, center, 10, (0, 0, 255), -1)
        text = f"({center[0]}, {center[1]})"
        text_pos = (center[0] - 40, center[1] - 25) 
        cv2.putText(frame, text, text_pos, cv2.FONT_HERSHEY_SIMPLEX, 0.7, (155, 90, 65), 2)

    cv2.imshow("ClickToLoc", frame)
    key = cv2.waitKey(60)
    if key == ord("q"):
        break
    elif key == ord("h"):
        cicles.clear()

cap.release()
cv2.destroyAllWindows()
