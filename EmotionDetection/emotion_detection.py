"""Emotion detection module using Watson NLP Emotion Predict API."""

import json
import requests


def emotion_detector(text_to_analyse):
    """
    Detects emotions in the given text using Watson NLP Emotion Predict API.

    Returns a dictionary with emotion scores (anger, disgust, fear, joy,
    sadness) and the dominant_emotion key identifying the highest-scoring
    emotion. Returns None values for all keys on blank or invalid input.
    """
    # Task 7: Handle blank input
    if not text_to_analyse or text_to_analyse.strip() == "":
        return {
            'anger': None,
            'disgust': None,
            'fear': None,
            'joy': None,
            'sadness': None,
            'dominant_emotion': None
        }

    url = (
        'https://sn-watson-emotion.labs.skills.network/v1/'
        'watson.runtime.nlp.v1/NlpService/EmotionPredict'
    )
    headers = {
        "grpc-metadata-mm-model-id": "emotion_aggregated-workflow_lang_en_stock"
    }
    myobj = {"raw_document": {"text": text_to_analyse}}

    response = requests.post(url, json=myobj, headers=headers, timeout=10)

    # Task 7: Handle status code 400
    if response.status_code == 400:
        return {
            'anger': None,
            'disgust': None,
            'fear': None,
            'joy': None,
            'sadness': None,
            'dominant_emotion': None
        }

    # Parse response
    response_dict = json.loads(response.text)

    # Extract emotion predictions
    emotions = response_dict['emotionPredictions'][0]['emotion']

    anger_score   = emotions['anger']
    disgust_score = emotions['disgust']
    fear_score    = emotions['fear']
    joy_score     = emotions['joy']
    sadness_score = emotions['sadness']

    # Task 3: Find dominant emotion
    emotion_scores = {
        'anger':   anger_score,
        'disgust': disgust_score,
        'fear':    fear_score,
        'joy':     joy_score,
        'sadness': sadness_score
    }
    dominant_emotion = max(emotion_scores, key=emotion_scores.get)

    return {
        'anger':            anger_score,
        'disgust':          disgust_score,
        'fear':             fear_score,
        'joy':              joy_score,
        'sadness':          sadness_score,
        'dominant_emotion': dominant_emotion
    }
