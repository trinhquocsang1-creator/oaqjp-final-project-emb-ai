"use strict";

function RunSentimentAnalysis() {
    const text = document.getElementById("textToAnalyze").value;
    const output = document.getElementById("system_response");

    if (!text.trim()) {
        output.textContent = "Invalid text! Please try again!";
        return;
    }

    fetch(`/emotionDetector?textToAnalyze=${encodeURIComponent(text)}`)
        .then((response) => response.text().then((message) => {
            if (!response.ok) {
                throw new Error(message);
            }
            return message;
        }))
        .then((message) => {
            output.textContent = message;
        })
        .catch((error) => {
            output.textContent = error.message;
        });
}
