"""IBM Watson NLP emotion detection."""
import json
import requests


def emotion_detector(text_to_analyze):
    """Return emotion scores and the dominant emotion."""
    url = ("https://sn-watson-emotion.labs.skills.network/v1/"
           "watson.runtime.nlp.v1/NlpService/EmotionPredict")
    headers = {"grpc-metadata-mm-model-id": "emotion_aggregated-workflow_lang_en_stock"}
    response = requests.post(url, json={"raw_document": {"text": text_to_analyze}},
                             headers=headers, timeout=30)
    if response.status_code == 400 or not text_to_analyze.strip():
        return dict.fromkeys(("anger", "disgust", "fear", "joy", "sadness",
                              "dominant_emotion"))
    response.raise_for_status()
    result = json.loads(response.text)
    scores = result["emotionPredictions"][0]["emotion"]
    emotions = {key: scores[key] for key in ("anger", "disgust", "fear", "joy", "sadness")}
    emotions["dominant_emotion"] = max(emotions, key=emotions.get)
    return emotions
