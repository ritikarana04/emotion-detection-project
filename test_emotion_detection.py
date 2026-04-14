import unittest
from unittest.mock import patch
from EmotionDetection import emotion_detector

class TestEmotionDetector(unittest.TestCase):

    @patch("EmotionDetection.emotion_detection.requests.post")
    def test_joy(self, mock_post):
        mock_post.return_value.status_code = 200
        mock_post.return_value.json.return_value = {
            "emotionPredictions": [{
                "emotion": {
                    "anger": 0.1,
                    "disgust": 0.1,
                    "fear": 0.1,
                    "joy": 0.7,
                    "sadness": 0.0
                }
            }]
        }

        result = emotion_detector("I am happy")
        self.assertEqual(result['dominant_emotion'], 'joy')

    @patch("EmotionDetection.emotion_detection.requests.post")
    def test_anger(self, mock_post):
        mock_post.return_value.status_code = 200
        mock_post.return_value.json.return_value = {
            "emotionPredictions": [{
                "emotion": {
                    "anger": 0.8,
                    "disgust": 0.1,
                    "fear": 0.05,
                    "joy": 0.02,
                    "sadness": 0.03
                }
            }]
        }

        result = emotion_detector("I am angry")
        self.assertEqual(result['dominant_emotion'], 'anger')

    @patch("EmotionDetection.emotion_detection.requests.post")
    def test_sadness(self, mock_post):
        mock_post.return_value.status_code = 200
        mock_post.return_value.json.return_value = {
            "emotionPredictions": [{
                "emotion": {
                    "anger": 0.1,
                    "disgust": 0.1,
                    "fear": 0.1,
                    "joy": 0.1,
                    "sadness": 0.6
                }
            }]
        }

        result = emotion_detector("I am sad")
        self.assertEqual(result['dominant_emotion'], 'sadness')

if __name__ == "__main__":
    unittest.main()