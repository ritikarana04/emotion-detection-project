from flask import Flask, request
from EmotionDetection import emotion_detector

app = Flask(__name__)


@app.route("/")
def home():
    return "Emotion Detection App is running!"

@app.route("/emotionDetector", methods=["GET"])
def detect_emotion():
    text = request.args.get('text')

    if not text:
        return "Invalid text! Please try again.", 400

    result = emotion_detector(text)

    if result is None:
        return "Invalid text! Please try again.", 400

    response = (
        f"For the given statement, the system response is "
        f"'anger': {result['anger']}, "
        f"'disgust': {result['disgust']}, "
        f"'fear': {result['fear']}, "
        f"'joy': {result['joy']} and "
        f"'sadness': {result['sadness']}. "
        f"The dominant emotion is {result['dominant_emotion']}."
    )

    return response


if __name__ == "__main__":
    app.run(debug=True)