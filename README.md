# AI Physio Assistant

Early prototype of a physiotherapy assistant: real-time full-body pose detection
from a webcam with MediaPipe Pose, drawing the skeleton on the live video.

## Run
```bash
pip install -r requirements.txt
python pose_detection.py   # press Q to quit
```

## Roadmap
- Joint-angle computation (knee, hip, elbow) from landmarks
- Exercise repetition counting and form feedback
