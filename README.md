# Emotion Detector

## AI-Based Web Application – IBM AI Developer Professional Certificate Final Project

### Project Overview
This project is an **AI-powered Emotion Detection** web application built using the **Watson NLP Emotion Predict API** and deployed with **Flask**. It analyses input text and returns emotion scores along with the dominant emotion.

### Features
- Detects five core emotions: **anger**, **disgust**, **fear**, **joy**, **sadness**
- Identifies the **dominant emotion** from analysed text
- Error handling for blank/invalid inputs (HTTP 400)
- RESTful web deployment via Flask
- Unit tested with `unittest`
- Static code analysis with `pylint` (score: 10/10)

### Project Structure
```
emotion-detector/
├── EmotionDetection/
│   ├── __init__.py          # Package initializer
│   └── emotion_detection.py # Core emotion detection logic
├── templates/
│   └── index.html           # Web UI
├── server.py                # Flask web server
├── test_emotion_detection.py# Unit tests
└── README.md
```

### Tasks Completed
| # | Task |
|---|------|
| 1 | Clone the project repository |
| 2 | Create emotion detection using Watson NLP |
| 3 | Format the output |
| 4 | Package the application |
| 5 | Run unit tests |
| 6 | Web deployment with Flask |
| 7 | Incorporate error handling |
| 8 | Run static code analysis |

### How to Run
```bash
pip install flask requests
python server.py
```
Then open: `http://localhost:5000`

### API Endpoint
```
GET /emotionDetector?textToAnalyse=<your text here>
```

### Technologies Used
- Python 3.x
- Flask
- IBM Watson NLP (Emotion Predict API)
- unittest
- pylint
