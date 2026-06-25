import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from deepface import DeepFace
import cv2
import time

from information_module.info import show_information, unknown_person
from information_module import info

print("INFO FILE:", info.__file__)

db_path = "face_module/faces"

cam = cv2.VideoCapture(0)

print("Starting recognition...")

last_check = 0
busy = False
last_name = ""


while True:

    ret, frame = cam.read()

    if not ret:
        break

    cv2.imshow("Camera", frame)

    # check every 5 seconds
    if time.time() - last_check > 5:

        cv2.imwrite("temp.jpg", frame)

        try:

            result = DeepFace.find(
                img_path="temp.jpg",
                db_path=db_path,
                enforce_detection=False
            )

            # =========================
            # PERSON FOUND
            # =========================

            if len(result) > 0 and len(result[0]) > 0:

                identity = result[0].iloc[0]["identity"]

                name = identity.split("\\")[-2]

                print("Hello", name)

                # ✅ speak only when new person detected
                if name != last_name and not busy:

                    busy = True

                    print("CALLING show_information")

                    show_information(name)

                    last_name = name

                    busy = False

            # =========================
            # UNKNOWN PERSON
            # =========================

            else:

                print("Unknown person")

                # ✅ speak only once for unknown
                if last_name != "unknown" and not busy:

                    busy = True

                    unknown_person()

                    last_name = "unknown"

                    busy = False

        except Exception as e:
            print("Error:", e)

        last_check = time.time()

    if cv2.waitKey(1) == ord("q"):
        break


cam.release()
cv2.destroyAllWindows()