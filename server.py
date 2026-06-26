"""Flask server for Emotion Detection web application."""

from flask import Flask, render_template, request
from EmotionDetection.emotion_detection import emotion_detector

app = Flask("Emotion Detector")


@app.route("/emotionDetector")
def sent_detector():
    """
    Endpoint that receives text, runs emotion detection,
    and returns a formatted result string.
    Handles blank input (Task 7).
    """
    text_to_analyse = request.args.get('textToAnalyse')

    result = emotion_detector(text_to_analyse)

    # Task 7: Handle blank / invalid input
    if result['dominant_emotion'] is None:
        return "Invalid text! Please try again."

    # Task 3: Format the output
    output = (
        f"For the given statement, the system response is "
        f"'anger': {result['anger']}, "
        f"'disgust': {result['disgust']}, "
        f"'fear': {result['fear']}, "
        f"'joy': {result['joy']} and "
        f"'sadness': {result['sadness']}. "
        f"The dominant emotion is {result['dominant_emotion']}."
    )
    return output


@app.route("/")
def render_index_page():
    """Serve the main index page."""
    return render_template('index.html')


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
