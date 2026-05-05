import cv2
import mediapipe as mp

# Initialize MediaPipe
mp_hands = mp.solutions.hands
hands = mp_hands.Hands()
mp_draw = mp.solutions.drawing_utils

# Start camera (try 0, if not working change to 1)
cap = cv2.VideoCapture(0)

# Check if camera opened
if not cap.isOpened():
    print("❌ Camera not working")
    exit()

while True:
    success, img = cap.read()

    if not success:
        print("❌ Failed to read frame")
        break

    print("Running...")  # Debug line

    # Convert image to RGB
    img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

    # Process image
    results = hands.process(img_rgb)

    # Draw hand landmarks
    if results.multi_hand_landmarks:
        for hand_landmarks in results.multi_hand_landmarks:
            mp_draw.draw_landmarks(
                img,
                hand_landmarks,
                mp_hands.HAND_CONNECTIONS
            )

    # Show output window
    cv2.imshow("Hand Tracker", img)

    # Press 'q' to exit
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()