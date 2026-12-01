import cv2
import mediapipe as mp

# Initialize MediaPipe Pose
mp_pose = mp.solutions.pose

pose = mp_pose.Pose(
    min_detection_confidence=0.5,
    min_tracking_confidence=0.5
)

# Drawing utilities
mp_draw = mp.solutions.drawing_utils

# Open webcam
cap = cv2.VideoCapture(0)
if not cap.isOpened():
    raise SystemExit("Could not open webcam (index 0).")

while True:
    success, frame = cap.read()

    if not success:
        print("Failed to capture frame")
        break

    # Flip image horizontally (mirror view)
    frame = cv2.flip(frame, 1)

    # Convert BGR to RGB
    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    # Process pose
    results = pose.process(rgb)

    # Draw landmarks
    if results.pose_landmarks:
        mp_draw.draw_landmarks(
            frame,
            results.pose_landmarks,
            mp_pose.POSE_CONNECTIONS
        )

    # Display title
    cv2.putText(
        frame,
        "AI Physio Assistant",
        (20, 40),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (0, 255, 0),
        2
    )

    # Show webcam feed
    cv2.imshow("Pose Detection", frame)

    # Exit on q
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Cleanup
pose.close()
cap.release()
cv2.destroyAllWindows()