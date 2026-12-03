"""Unit tests for the emotion detection application."""

import unittest
from unittest.mock import Mock, patch

from EmotionDetection import emotion_detector


class TestEmotionDetector(unittest.TestCase):
    """Test the emotion_detector function."""

    @patch("EmotionDetection.emotion_detection.requests.post")
    def test_joy_is_dominant(self, mock_post):
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = {
            "emotionPredictions": [{
                "emotion": {
                    "anger": 0.01,
                    "disgust": 0.02,
                    "fear": 0.03,
                    "joy": 0.90,
                    "sadness": 0.04,
                }
            }]
        }
        mock_post.return_value = mock_response

        result = emotion_detector("I am glad this happened")
        self.assertEqual(result["dominant_emotion"], "joy")
        self.assertEqual(result["joy"], 0.90)

    @patch("EmotionDetection.emotion_detection.requests.post")
    def test_anger_is_dominant(self, mock_post):
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = {
            "emotionPredictions": [{
                "emotion": {
                    "anger": 0.90,
                    "disgust": 0.02,
                    "fear": 0.03,
                    "joy": 0.01,
                    "sadness": 0.04,
                }
            }]
        }
        mock_post.return_value = mock_response

        result = emotion_detector("I hate working long hours")
        self.assertEqual(result["dominant_emotion"], "anger")
        self.assertEqual(result["anger"], 0.90)

    @patch("EmotionDetection.emotion_detection.requests.post")
    def test_sadness_is_dominant(self, mock_post):
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = {
            "emotionPredictions": [{
                "emotion": {
                    "anger": 0.01,
                    "disgust": 0.02,
                    "fear": 0.03,
                    "joy": 0.04,
                    "sadness": 0.90,
                }
            }]
        }
        mock_post.return_value = mock_response

        result = emotion_detector("I am feeling sad")
        self.assertEqual(result["dominant_emotion"], "sadness")
        self.assertEqual(result["sadness"], 0.90)

    @patch("EmotionDetection.emotion_detection.requests.post")
    def test_fear_is_dominant(self, mock_post):
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = {
            "emotionPredictions": [{
                "emotion": {
                    "anger": 0.01,
                    "disgust": 0.02,
                    "fear": 0.90,
                    "joy": 0.04,
                    "sadness": 0.05,
                }
            }]
        }
        mock_post.return_value = mock_response

        result = emotion_detector("I am afraid")
        self.assertEqual(result["dominant_emotion"], "fear")
        self.assertEqual(result["fear"], 0.90)

    @patch("EmotionDetection.emotion_detection.requests.post")
    def test_disgust_is_dominant(self, mock_post):
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = {
            "emotionPredictions": [{
                "emotion": {
                    "anger": 0.01,
                    "disgust": 0.90,
                    "fear": 0.03,
                    "joy": 0.04,
                    "sadness": 0.05,
                }
            }]
        }
        mock_post.return_value = mock_response

        result = emotion_detector("That is disgusting")
        self.assertEqual(result["dominant_emotion"], "disgust")
        self.assertEqual(result["disgust"], 0.90)

    def test_blank_input_returns_empty_scores(self):
        result = emotion_detector("   ")
        self.assertIsNone(result["dominant_emotion"])
        self.assertIsNone(result["anger"])


if __name__ == "__main__":
    unittest.main()
