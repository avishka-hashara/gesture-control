import utils.transport
import utils.session
import cv2
import mediapipe as mp

# Initialize MediaPipe Hands
mp_hands = mp.solutions.hands
hands = mp_hands.Hands(min_detection_confidence=0.7, min_tracking_confidence=0.7)
mp_draw = mp.solutions.drawing_utils

# Initialize Webcam
cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()
    if not ret:
        break

    # Convert the frame to RGB
    frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    # Process the frame and get landmarks
    results = hands.process(frame_rgb)

    # Check if hands are detected
    message = ""
    if results.multi_hand_landmarks:
        for landmarks in results.multi_hand_landmarks:
            # Get landmark points
            wrist_y = landmarks.landmark[0].y  # Wrist position (landmark 0)
            finger_tips_y = [
                landmarks.landmark[4].y,  # Thumb tip
                landmarks.landmark[8].y,  # Index tip
                landmarks.landmark[12].y, # Middle tip
                landmarks.landmark[16].y, # Ring tip
                landmarks.landmark[20].y  # Pinky tip
            ]

            # If all fingertips are above the wrist → Palm up (Follow)
            if all(y < wrist_y for y in finger_tips_y):
                message = "Follow"

            # If all fingertips are below the wrist → Palm down (Stop)
            elif all(y > wrist_y for y in finger_tips_y):
                message = "Stop"

            # Draw landmarks on the hand
            mp_draw.draw_landmarks(frame, landmarks, mp_hands.HAND_CONNECTIONS)

    # Display the message on the screen
    if message:
        cv2.putText(frame, message, (50, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)

    # Show the frame
    cv2.imshow("Gesture Control Prototype", frame)

    # Exit on 'q' key
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
