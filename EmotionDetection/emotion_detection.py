"""Detect emotions in text by using the Watson NLP Emotion Predict service."""

import json

import requests

WATSON_EMOTION_URL = (
    "https://sn-watson-emotion.labs.skills.network/"
    "v1/watson.runtime.nlp.v1/NlpService/EmotionPredict"
)
WATSON_HEADERS = {
    "grpc-metadata-mm-model-id": "emotion_aggregated-workflow_lang_en_stock"
}
EMOTION_KEYS = ("anger", "disgust", "fear", "joy", "sadness")


def _empty_result():
    """Return the result format used for invalid input or service failures."""
    return {
        "anger": None,
        "disgust": None,
        "fear": None,
        "joy": None,
        "sadness": None,
        "dominant_emotion": None,
    }


def emotion_detector(text_to_analyze):
    """Return emotion scores and the dominant emotion for the supplied text."""
    if not isinstance(text_to_analyze, str) or not text_to_analyze.strip():
        return _empty_result()

    payload = {"raw_document": {"text": text_to_analyze}}

    try:
        response = requests.post(
            WATSON_EMOTION_URL,
            json=payload,
            headers=WATSON_HEADERS,
            timeout=30,
        )
    except requests.RequestException:
        return _empty_result()

    if response.status_code == 400:
        return _empty_result()

    try:
        response.raise_for_status()
        formatted_response = json.loads(response.text)
        emotions = formatted_response["emotionPredictions"][0]["emotion"]
        emotion_scores = {key: emotions[key] for key in EMOTION_KEYS}
    except (
        requests.RequestException,
        json.JSONDecodeError,
        KeyError,
        IndexError,
        TypeError,
    ):
        return _empty_result()

    emotion_scores["dominant_emotion"] = max(
        emotion_scores,
        key=emotion_scores.get,
    )
    return emotion_scores
