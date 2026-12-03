# Final project

## Emotion Detector

A Flask web application that uses the IBM Watson NLP Emotion Predict service to detect anger, disgust, fear, joy, and sadness in a text statement.

## Setup

```bash
python -m pip install -r requirements.txt
```

## Run the application

```bash
python server.py
```

Open http://127.0.0.1:5000 in a browser.

## Run unit tests

```bash
python -m unittest -v
```

## Static code analysis

```bash
pylint server.py
```
