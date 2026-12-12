
import cv2
import numpy as np

# FROST - Interactive Ice Magic

print("❄️ Welcome to FROST!")
print("Starting Ice Magic...")

# Open laptop camera
camera = cv2.VideoCapture(0)

while True:
    success, frame = camera.read()

    if not success:
        print("Camera not detected!")
        break

    # Flip camera for mirror effect
    frame = cv2.flip(frame, 1)

    # Add FROST title
    cv2.putText(
        frame,
        "FROST - ICE MAGIC",
        (30, 50),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (255, 200, 100),
        2
    )

    cv2.imshow("FROST", frame)

    # Press Q to quit
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

camera.release()
cv2.destroyAllWindows()
