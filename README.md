# Empathy Engine

## Project Overview

>This project was developed as part of the **Darwix.ai technical assignment – Challenge 1: The Empathy Engine**, which focuses on building an AI service that converts text into emotionally expressive speech by detecting sentiment and dynamically adjusting voice parameters.


The system detects whether the text expresses a **positive, negative, or neutral emotion**, and modifies vocal parameters such as **speech rate and volume** to make the generated audio sound more natural and expressive.

---

## Features

* Accepts text input from the user through a web interface
* Performs sentiment analysis to detect emotion
* Classifies emotion into:

  * Positive
  * Negative
  * Neutral
* Dynamically adjusts speech parameters such as:

  * Speech rate
  * Volume
* Generates an audio file that reflects the detected emotion
* Provides an audio player for instant playback

---

## Technologies Used

* **Python**
* **Flask** – for the web interface
* **TextBlob** – for sentiment analysis
* **pyttsx3** – for text-to-speech generation
* **HTML + CSS** – for the user interface

---



## Emotion to Voice Mapping

The detected emotion determines how the speech is generated.

| Emotion  | Speech Rate | Volume         |
| -------- | ----------- | -------------- |
| Positive | Faster      | Normal         |
| Negative | Slower      | Slightly Lower |
| Neutral  | Normal      | Normal         |

This mapping helps create a more expressive voice output compared to standard monotonic speech.

---


## Setup Instructions

### 1. Clone the Repository

```
git clone 'github url'
cd empathy-engine
```

### 2. Install Dependencies

```
pip install -r requirements.txt
```

### 3. Run the Application

```
python app.py
```

### 4. Open the Application

Open your browser and go to:

```
http://127.0.0.1:5000
```

---

## How to Use

1. Enter any text into the input box.
2. Click **Generate Voice**.
3. The system analyzes the emotion in the text.
4. Speech is generated with modified vocal parameters.
5. The resulting audio can be played directly in the browser.

---

## Design Decisions

### Emotion Detection

TextBlob was used for sentiment analysis because it provides a simple and lightweight way to detect emotional polarity in text.

### Voice Generation

The **pyttsx3** library was chosen because it works offline and allows modification of voice properties such as rate and volume.

### Web Interface

A minimal Flask-based interface was implemented to make the system easy to demonstrate and interact with.

---

## Future Improvements

* Add more granular emotions (e.g., excited, angry, concerned)
* Modify additional voice parameters such as pitch
* Add emotion intensity scaling
* Integrate more advanced emotion models using Hugging Face
* Support multiple voices and languages

---


