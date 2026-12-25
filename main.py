
import cv2

# Start webcam
cap = cv2.VideoCapture(0)

while True:
    success, frame = cap.read()

    if not success:
        print("Camera not detected!")
        break

    frame = cv2.flip(frame, 1)

    cv2.imshow("Virtual Air Canvas - Camera Test", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
