# Emotion Detection Project

## 📌 Project Overview

This project is an Emotion Detection application that uses Natural Language Processing (NLP) techniques to analyze text and identify emotions such as anger, disgust, fear, joy, and sadness.

The application is built using Python and deployed as a web application using Flask.

---

## 🚀 Features

* Detects emotions from user input text
* Returns structured JSON output
* Identifies dominant emotion
* Web interface using Flask
* Error handling for invalid inputs
* Unit testing implemented
* Static code analysis performed

---

## 🛠️ Technologies Used

* Python 3
* Flask
* Requests
* unittest (for testing)
* Pylint (for static code analysis)

---

## 📁 Project Structure

```
emotion-detection-project/
│
├── EmotionDetection/
│   ├── __init__.py
│   └── emotion_detection.py
│
├── test_emotion_detection.py
├── server.py
└── README.md
```

---

## ⚙️ Installation & Setup

### 1. Clone the repository

```
git clone https://github.com/ritikarana04/emotion-detection-project.git
cd emotion-detection-project
```

### 2. Create virtual environment

```
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

```
pip install flask requests pylint
```

---

## ▶️ Running the Application

Start the Flask server:

```
python3 server.py
```

Open your browser and go to:

```
http://127.0.0.1:5000/emotionDetector?text=I am happy
```

---

## 🧪 Running Unit Tests

```
python3 -m unittest
```

---

## ⚠️ Error Handling

* Returns error message for empty input
* Handles invalid API responses

---

## 📊 Example Output

```
For the given statement, the system response is 
'anger': 0.1, 'disgust': 0.1, 'fear': 0.1, 
'joy': 0.6 and 'sadness': 0.1. 
The dominant emotion is joy.
```

---

## 🧹 Static Code Analysis

Run pylint:

```
pylint server.py
```

---

## 📌 Conclusion

This project demonstrates the integration of NLP with a web application, including testing, error handling, and deployment.

---

## 👩‍💻 Author

Ritika Rana
