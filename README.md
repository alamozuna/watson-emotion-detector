# Watson NLP Emotion Detector

A Flask web application for the IBM/Coursera final project. It submits text to the Watson NLP Emotion Predict service, returns scores for anger, disgust, fear, joy, and sadness, and identifies the dominant emotion.

## Project structure

```text
.
├── EmotionDetection/
│   ├── __init__.py
│   └── emotion_detection.py
├── static/
│   └── mywebscript.js
├── templates/
│   └── index.html
├── server.py
├── test_emotion_detection.py
└── requirements.txt
```

## Setup

### Windows PowerShell

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
py -m pip install --upgrade pip
pip install -r requirements.txt
```

### macOS/Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## Run the required checks

```bash
python -m unittest test_emotion_detection.py -v
pylint server.py
python server.py
```

Open `http://localhost:5000` after starting the server.

> The embedded Skills Network Watson endpoint may only be reachable from the course lab environment. If it is unavailable on a local machine, run the tests and server from the IBM Skills Network Cloud IDE used by the course.
