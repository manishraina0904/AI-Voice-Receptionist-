import cv2
import os

name = input("Enter your name: ")

folder = "face_module/faces"

if not os.path.exists(folder):
    os.makedirs(folder)

cam = cv2.VideoCapture(0)

count = 0

while True:
    ret, frame = cam.read()

    cv2.imshow("Capture Face", frame)

    key = cv2.waitKey(1)

    if key == ord('s'):
        file_name = f"{folder}/{name}_{count}.jpg"
        cv2.imwrite(file_name, frame)
        print("Saved:", file_name)
        count += 1

    if key == ord('q'):
        break

cam.release()
cv2.destroyAllWindows()