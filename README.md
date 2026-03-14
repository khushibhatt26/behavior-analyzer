# Facial Behavior Analyzer

A real-time computer vision project that analyzes facial micro-movements using Python, OpenCV, and MediaPipe.

## Features

- Eye blink detection using Eye Aspect Ratio (EAR)
- Head movement detection
- Real-time facial landmark tracking
- Stress score estimation based on behavioral signals

## Technologies Used

- Python
- OpenCV
- MediaPipe
- NumPy

## Installation

Clone the repository:

git clone https://github.com/YOUR_USERNAME/facial-behavior-analyzer.git

Create virtual environment:

python3.11 -m venv venv

Activate environment:

source venv/bin/activate

Install dependencies:

pip install -r requirements.txt

Run the project:

python main.py

## Controls

Press ESC to exit the application.

## Project Structure

behavior_analyzer/
│
├── main.py
├── blink_detector.py
├── head_pose.py
├── stress_analyzer.py
├── utils.py
└── requireme