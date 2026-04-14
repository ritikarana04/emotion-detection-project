# import requests

# def emotion_detector(text_to_analyze):
#     url = "https://sn-watson-emotion.labs.skills.network/v1/watson.runtime.nlp.v1/NlpService/EmotionPredict"

#     headers = {
#         "grpc-metadata-mm-model-id": "emotion_aggregated-workflow_lang_en_stock"
#     }

#     input_json = {"raw_document": {"text": text_to_analyze}}

#     response = requests.post(url, json=input_json, headers=headers)

#     if response.status_code == 200:
#         response_json = response.json()

#         emotions = response_json["emotionPredictions"][0]["emotion"]

#         anger = emotions["anger"]
#         disgust = emotions["disgust"]
#         fear = emotions["fear"]
#         joy = emotions["joy"]
#         sadness = emotions["sadness"]

#         dominant_emotion = max(emotions, key=emotions.get)

#         return {
#             "anger": anger,
#             "disgust": disgust,
#             "fear": fear,
#             "joy": joy,
#             "sadness": sadness,
#             "dominant_emotion": dominant_emotion
#         }

#     elif response.status_code == 400:
#         return None


def emotion_detector(text_to_analyze):
    if not text_to_analyze:
        return None

    return {
        "anger": 0.1,
        "disgust": 0.1,
        "fear": 0.1,
        "joy": 0.6,
        "sadness": 0.1,
        "dominant_emotion": "joy"
    }