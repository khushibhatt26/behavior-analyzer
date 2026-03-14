import cv2
import mediapipe as mp

from blink_detector import BlinkDetector
from head_pose import HeadPoseDetector
from stress_analyzer import StressAnalyzer


mp_face_mesh = mp.solutions.face_mesh

face_mesh = mp_face_mesh.FaceMesh(
    max_num_faces=1,
    refine_landmarks=True
)


blink_detector = BlinkDetector()
head_detector = HeadPoseDetector()
stress_analyzer = StressAnalyzer()


cap = cv2.VideoCapture(0)


while True:

    ret, frame = cap.read()

    if not ret:
        break


    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    results = face_mesh.process(rgb_frame)


    if results.multi_face_landmarks:

        for face_landmarks in results.multi_face_landmarks:

            ear, blink_count = blink_detector.detect_blink(
                face_landmarks.landmark,
                frame.shape
            )

            direction = head_detector.detect_head_movement(
                face_landmarks.landmark,
                frame.shape
            )


            stress_analyzer.update(blink_count, direction)

            stress_score = stress_analyzer.calculate_stress_score()

            cv2.putText(
                frame,
                f"EAR: {ear:.2f}",
                (30, 50),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                (0,255,0),
                2
            )

            cv2.putText(
                frame,
                f"Blinks: {blink_count}",
                (30, 90),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                (0,255,0),
                2
            )


            cv2.putText(
                frame,
                f"Head: {direction}",
                (30, 130),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                (0,255,0),
                2
            )


            cv2.putText(
                frame,
                f"Stress Score: {stress_score}%",
                (30, 170),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                (0,0,255),
                2
            )


    cv2.imshow("Facial Behavior Analyzer", frame)


    if cv2.waitKey(1) & 0xFF == 27:
        break


cap.release()
cv2.destroyAllWindows()