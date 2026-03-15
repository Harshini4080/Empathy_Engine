from flask import Flask, render_template, request
import pyttsx3
from textblob import TextBlob

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        text = request.form["text"]

        blob = TextBlob(text)
        sentiment = blob.sentiment.polarity

        if sentiment > 0:
            emotion = "positive"
        elif sentiment < 0:
            emotion = "negative"
        else:
            emotion = "neutral"

        engine = pyttsx3.init()
        rate = engine.getProperty('rate')

        if emotion == "positive":
            engine.setProperty('rate', rate + 40)
        elif emotion == "negative":
            engine.setProperty('rate', rate - 40)
        else:
            engine.setProperty('rate', rate)

        engine.save_to_file(text, "static/output.wav")
        engine.runAndWait()

        return render_template("index.html", emotion=emotion, audio=True)

    return render_template("index.html", audio=False)


if __name__ == "__main__":
    app.run(debug=True)